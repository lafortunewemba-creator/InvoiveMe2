import mysql
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

from database import get_db_connection, init_db
from decimal import Decimal, InvalidOperation


app = Flask(__name__)
# ==========================================
# GESTION DE LA LANGUE
# ==========================================

@app.route("/set-language/<language>")
def set_language(language):

    if language not in ["fr", "en"]:
        language = "fr"

    session["language"] = language

    # Retourner à la page où se trouvait l'utilisateur
    page_precedente = request.referrer

    if page_precedente:
        return redirect(page_precedente)

    return redirect(url_for("index"))

# Clé utilisée pour sécuriser les sessions
app.secret_key = "invoiceme-secret-key-change-moi"
#==========================
#connexion a mysql
#==========================
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="invoiceme",
    )


# Initialiser la base de données
init_db()


@app.route("/")
def accueil():
    return render_template("index.html")


# ==========================
# INSCRIPTION
# ==========================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]

        if not name or not email or not password:
            return "Veuillez remplir tous les champs."

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Vérifier si l'utilisateur existe déjà
        cursor.execute(
            "SELECT id FROM users WHERE email = %s",
            (email,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            cursor.close()
            connection.close()

            return "Cette adresse email est déjà utilisée."

        # Sécuriser le mot de passe
        hashed_password = generate_password_hash(password)

        # Créer le compte
        cursor.execute(
            """
            INSERT INTO users (name, email, password)
            VALUES (%s, %s, %s)
            """,
            (name, email, hashed_password)
        )

        connection.commit()

        cursor.close()
        connection.close()

        return redirect(url_for("login"))

    return render_template("register.html")

# ==========================
# CONNEXION
# ==========================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"].strip().lower()
        password = request.form["password"]

        connection = get_db_connection()

        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (email,)
        )

        user = cursor.fetchone()

        cursor.close()
        connection.close()

        if user and check_password_hash(
            user["password"],
            password
        ):

            session["user_id"] = user["id"]
            session["user_name"] = user["name"]

            return redirect(url_for("dashboard"))

        return "Email ou mot de passe incorrect."

    return render_template("login.html")

# ==========================
# TABLEAU DE BORD
# ==========================

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # ==============================
    # RECHERCHE
    # ==============================

    recherche = request.args.get("recherche", "").strip()

    if recherche:

        cursor.execute("""
            SELECT *
            FROM invoices
            WHERE user_id = %s
            AND (
                invoice_number LIKE %s
                OR client_name LIKE %s
            )
            ORDER BY id DESC
        """, (
            session["user_id"],
            f"%{recherche}%",
            f"%{recherche}%"
        ))

    else:

        cursor.execute("""
            SELECT *
            FROM invoices
            WHERE user_id = %s
            ORDER BY id DESC
        """, (session["user_id"],))

    factures = cursor.fetchall()

    # ==============================
    # NOMBRE DE FACTURES
    # ==============================

    cursor.execute("""
        SELECT COUNT(*) AS nombre
        FROM invoices
        WHERE user_id = %s
    """, (session["user_id"],))

    facture = cursor.fetchone()["nombre"]

    # ==============================
    # TOTAL FACTURÉ
    # ==============================

    cursor.execute("""
        SELECT COALESCE(SUM(total), 0) AS total
        FROM invoices
        WHERE user_id = %s
    """, (session["user_id"],))

    total_facture = cursor.fetchone()["total"]

    # ==============================
    # TOTAL ENCAISSÉ
    # ==============================

    cursor.execute("""
        SELECT COALESCE(SUM(p.amount), 0) AS total
        FROM payments p
        INNER JOIN invoices i
            ON p.invoice_id = i.id
        WHERE i.user_id = %s
    """, (session["user_id"],))

    total_encaisse = cursor.fetchone()["total"]

    # ==============================
    # TOTAL IMPAYÉ
    # ==============================

    cursor.execute("""
        SELECT COALESCE(SUM(total), 0) AS total
        FROM invoices
        WHERE user_id = %s
        AND status = 'Impayée'
    """, (session["user_id"],))

    total_impaye = cursor.fetchone()["total"]

    cursor.close()
    connection.close()

    return render_template(
        "dashboard.html",
        user_name=session["user_name"],
        facture=facture,
        total_facture=total_facture,
        total_encaisse=total_encaisse,
        total_impaye=total_impaye,
        invoices=factures,
        recherche=recherche
    )
@app.route("/invoice/delete/<int:invoice_id>", methods=["POST"])
def delete_invoice(invoice_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    connection = get_db_connection()
    cursor = connection.cursor()

    # Vérifier que la facture appartient bien à l'utilisateur connecté
    cursor.execute("""
        SELECT id
        FROM invoices
        WHERE id = %s
        AND user_id = %s
    """, (
        invoice_id,
        session["user_id"]
    ))

    facture = cursor.fetchone()

    if not facture:
        cursor.close()
        connection.close()
        return "Facture introuvable."

    # Supprimer d'abord les paiements liés
    cursor.execute("""
        DELETE FROM payments
        WHERE invoice_id = %s
    """, (invoice_id,))

    # Supprimer les services de la facture
    cursor.execute("""
        DELETE FROM invoice_items
        WHERE invoice_id = %s
    """, (invoice_id,))

    # Supprimer la facture
    cursor.execute("""
        DELETE FROM invoices
        WHERE id = %s
        AND user_id = %s
    """, (
        invoice_id,
        session["user_id"]
    ))

    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("dashboard"))


@app.route("/invoice/<int:invoice_id>")
def view_invoice(invoice_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)





    # ==========================
    # RÉCUPÉRER LA FACTURE
    # ==========================

    cursor.execute("""
        SELECT *
        FROM invoices
        WHERE id = %s
        AND user_id = %s
    """, (
        invoice_id,
        session["user_id"]
    ))
    invoice = cursor.fetchone()




    if not invoice:

        cursor.close()
        connection.close()

        return "Facture introuvable.", 404
        # ==========================
        # INFORMATIONS BANCAIRES
        # ==========================
    bank_cursor = connection.cursor(dictionary=True)
    bank_cursor.execute("""
            SELECT *
            FROM informations_bancaires
            WHERE user_id = %s
            ORDER BY id DESC
            LIMIT 1
        """, (session["user_id"],))

    bank_info = bank_cursor.fetchone()
    bank_cursor.close()





    # ==========================
    # RÉCUPÉRER LES SERVICES
    # ==========================

    cursor.execute("""
        SELECT
        id,
        invoice_id,
        description,
        quantity,
        unit_price,
        amount
        FROM invoice_items
        WHERE invoice_id = %s
        ORDER BY id ASC
    """, (invoice_id,))

    items = cursor.fetchall()


    # ==========================
    # RÉCUPÉRER LES PAIEMENTS
    # ==========================

    cursor.execute("""
        SELECT *
        FROM payments
        WHERE invoice_id = %s
        ORDER BY id DESC
    """, (invoice_id,))

    payments = cursor.fetchall()


    # ==========================
    # TOTAL DES PAIEMENTS
    # ==========================

    cursor.execute("""
        SELECT COALESCE(SUM(amount), 0) AS total_paid
        FROM payments
        WHERE invoice_id = %s
    """, (invoice_id,))

    resultat = cursor.fetchone()

    total_paid = resultat["total_paid"]


    # ==========================
    # CONVERSION EN DECIMAL
    # ==========================

    if total_paid is None:
        total_paid = Decimal("0")

    else:
        total_paid = Decimal(str(total_paid))


    total_facture = invoice["total"]

    if total_facture is None:
        total_facture = Decimal("0")

    else:
        total_facture = Decimal(str(total_facture))


    # ==========================
    # RESTE À PAYER
    # ==========================

    remaining = total_facture - total_paid

    if remaining < 0:
        remaining = Decimal("0")


    cursor.close()
    connection.close()


    # ==========================
    # AFFICHER LA PAGE
    # ==========================

    return render_template(
        "view_invoice.html",
        invoice=invoice,
        items=items,
        payments=payments,
        total_paid=total_paid,
        remaining=remaining,
        bank_info=bank_info
    )



@app.route("/invoice/<int:invoice_id>/payment", methods=["POST"])
def add_payment(invoice_id):

    if "user_id" not in session:
        return redirect(url_for("login"))

    amount_text = request.form.get("amount", "").strip()

    if not amount_text:
        return "Veuillez entrer un montant."

    try:
        amount = Decimal(amount_text)

    except Exception:
        return "Le montant du paiement est incorrect."

    if amount <= Decimal("0"):
        return "Le montant doit être supérieur à 0."


    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        # ==========================
        # RÉCUPÉRER LA FACTURE
        # ==========================

        cursor.execute("""
            SELECT id, total
            FROM invoices
            WHERE id = %s
            AND user_id = %s
        """, (
            invoice_id,
            session["user_id"]
        ))

        invoice = cursor.fetchone()

        if not invoice:
            return "Facture introuvable.", 404


        # ==========================
        # TOTAL DÉJÀ PAYÉ
        # ==========================

        cursor.execute("""
            SELECT COALESCE(SUM(amount), 0) AS total_paye
            FROM payments
            WHERE invoice_id = %s
        """, (invoice_id,))

        resultat = cursor.fetchone()

        total_paye = resultat["total_paye"]

        if total_paye is None:
            total_paye = Decimal("0")

        else:
            total_paye = Decimal(str(total_paye))


        # ==========================
        # TOTAL DE LA FACTURE
        # ==========================

        total_facture = invoice["total"]

        if total_facture is None:
            total_facture = Decimal("0")

        else:
            total_facture = Decimal(str(total_facture))


        # ==========================
        # RESTE À PAYER
        # ==========================

        reste = total_facture - total_paye

        if reste < Decimal("0"):
            reste = Decimal("0")


        # ==========================
        # VÉRIFIER LE PAIEMENT
        # ==========================

        if amount > reste:

            return (
                f"Le paiement dépasse le montant restant "
                f"à payer : {reste} FCFA."
            )


        # ==========================
        # ENREGISTRER LE PAIEMENT
        # ==========================

        cursor.execute("""
            INSERT INTO payments (
                invoice_id,
                amount,
                payment_date
            )
            VALUES (%s, %s, CURDATE())
        """, (
            invoice_id,
            amount
        ))


        # ==========================
        # NOUVEAU TOTAL PAYÉ
        # ==========================

        nouveau_total_paye = total_paye + amount


        # ==========================
        # NOUVEAU STATUT
        # ==========================

        if nouveau_total_paye >= total_facture:

            status = "Payée"

        else:

            status = "Partiellement payée"


        # ==========================
        # METTRE À JOUR LA FACTURE
        # ==========================

        cursor.execute("""
            UPDATE invoices
            SET status = %s
            WHERE id = %s
            AND user_id = %s
        """, (
            status,
            invoice_id,
            session["user_id"]
        ))


        connection.commit()


    except Exception as erreur:

        connection.rollback()

        return f"Erreur lors de l'enregistrement du paiement : {erreur}"


    finally:

        cursor.close()
        connection.close()


    # ==========================
    # RETOUR SUR LA FACTURE
    # ==========================

    return redirect(
        url_for(
            "view_invoice",
            invoice_id=invoice_id
        )
    )
# ==========================
# DECONNEXION
# ==========================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("accueil"))


# ==========================
# NOUVELLE FACTURE
# ==========================

@app.route("/invoice/new", methods=["GET"])
def new_invoice():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("new_invoice.html")


# ==========================
# ENREGISTRER UNE FACTURE
# ==========================


# ============================================================
# ENREGISTRER UNE NOUVELLE FACTURE
# ============================================================

@app.route("/invoice/save", methods=["POST"])
def save_invoice():

    if "user_id" not in session:
        return redirect(url_for("login"))

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        # ==========================================
        # INFORMATIONS CLIENT
        # ==========================================

        client_name = request.form.get("client_name", "").strip()
        client_phone = request.form.get("client_phone", "").strip()
        client_email = request.form.get("client_email", "").strip()
        client_address = request.form.get("client_address", "").strip()

        invoice_date = request.form.get("invoice_date", "")
        due_date = request.form.get("due_date", "")
        subject = request.form.get("subject", "")
        bank_name = request.form.get("banque", "").strip()
        account_holder = request.form.get("titulaire_compte", "").strip()
        account_number = request.form.get("numero_compte", "").strip()
        iban = request.form.get("iban", "").strip()
        swift_bic = request.form.get("swift_bic", "").strip()

        # ==========================================
        # VÉRIFICATION DU CLIENT
        # ==========================================

        if not client_name:
            return "Veuillez entrer le nom du client.", 400

        # ==========================================
        # RÉCUPÉRER LES SERVICES
        # ==========================================

        descriptions = request.form.getlist("description[]")
        quantities = request.form.getlist("quantity[]")
        prices = request.form.getlist("price[]")
        print("DESCRIPTIONS:",descriptions)
        print("QUANTITIES:",quantities)
        print("PRICES:",prices)

        # ==========================================
        # CALCUL DES SERVICES
        # ==========================================

        subtotal = Decimal("0")

        services = []

        for i in range(len(descriptions)):

            description = descriptions[i].strip()

            # Ignorer les lignes complètement vides
            if not description:
                continue

            quantity = Decimal(
                str(quantities[i])
            )

            unit_price = Decimal(
                str(prices[i])
            )

            amount = quantity * unit_price

            subtotal += amount

            services.append({
                "description": description,
                "quantity": quantity,
                "unit_price": unit_price,
                "amount": amount
            })

        # ==========================================
        # REMISE
        # ==========================================

        discount = Decimal(
            str(request.form.get("discount", "0") or "0")
        )

        # ==========================================
        # TVA
        # ==========================================

        tax = Decimal(
            str(request.form.get("tax", "0") or "0")
        )

        # ==========================================
        # TOTAL
        # ==========================================

        total = subtotal - discount + tax

        if total < 0:
            total = Decimal("0")

        # ==========================================
        # GÉNÉRER UN NUMÉRO TEMPORAIRE UNIQUE
        # ==========================================

        import uuid

        temporary_number = "TEMP-" + uuid.uuid4().hex

        # ==========================================
        # CRÉER LA FACTURE
        # ==========================================

        cursor.execute("""
            INSERT INTO invoices (
                user_id,
                invoice_number,
                client_name,
                client_phone,
                client_email,
                client_address,
                invoice_date,
                due_date,
                subject,
                subtotal,
                discount,
                tax,
                total,
                status
            )
            VALUES (
                %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s,
                %s, %s, %s, %s
            )
        """, (
            session["user_id"],
            temporary_number,
            client_name,
            client_phone,
            client_email,
            client_address,
            invoice_date or None,
            due_date or None,
            subject,
            subtotal,
            discount,
            tax,
            total,
            "Impayée"
        ))

        # ==========================================
        # RÉCUPÉRER L'ID DE LA FACTURE
        # ==========================================

        invoice_id = cursor.lastrowid

        # ==========================================
        # NUMÉRO DE FACTURE
        # ==========================================

        year = datetime.now().year

        cursor.execute("""
            SELECT MAX(
                CAST(
                    SUBSTRING(invoice_number, 10)
                    AS UNSIGNED
                )
            )
            FROM invoices
            WHERE invoice_number LIKE %s
        """, (
            f"INV-{year}-%",
        ))

        result = cursor.fetchone()

        if result and result[0] is not None:
            next_number = int(result[0]) + 1
        else:
            next_number = 1

        invoice_number = f"INV-{year}-{next_number:04d}"

        # ==========================================
        # METTRE À JOUR LE NUMÉRO
        # ==========================================

        cursor.execute("""
            UPDATE invoices
            SET invoice_number = %s
            WHERE id = %s
        """, (
            invoice_number,
            invoice_id
        ))

        # ==========================================
        # ENREGISTRER LES PRODUITS / SERVICES
        # ==========================================

        for service in services:

            cursor.execute("""
                INSERT INTO invoice_items (
                    invoice_id,
                    description,
                    quantity,
                    unit_price,
                    amount
                )
                VALUES (
                    %s, %s, %s, %s, %s
                )
            """, (
                invoice_id,
                service["description"],
                service["quantity"],
                service["unit_price"],
                service["amount"]
            ))
            # ==========================================
            # ENREGISTRER LES INFORMATIONS BANCAIRES
            # ==========================================

            cursor.execute("""
                INSERT INTO informations_bancaires (
                    user_id,
                    banque,
                    titulaire_compte,
                    numero_compte,
                    iban,
                    swift_bic
                )
                VALUES (
                    %s, %s, %s, %s, %s, %s
                )
            """, (
                session["user_id"],
                bank_name or None,
                account_holder or None,
                account_number or None,
                iban or None,
                swift_bic or None
            ))

        # ==========================================
        # VALIDATION
        # ==========================================

        connection.commit()

        print("======================================")
        print("FACTURE CRÉÉE")
        print("ID :", invoice_id)
        print("NUMÉRO :", invoice_number)
        print("SERVICES :", len(services))
        print("SOUS-TOTAL :", subtotal)
        print("TOTAL :", total)
        print("======================================")

    except Exception as e:

        connection.rollback()

        print("ERREUR SAVE INVOICE :", e)

        return f"Erreur lors de l'enregistrement : {e}", 500

    finally:

        cursor.close()
        connection.close()

    # ==========================================
    # AFFICHER LA FACTURE
    # ==========================================

    return redirect(
        url_for(
            "view_invoice",
            invoice_id=invoice_id
        )
    )
# ==========================
# LANCEMENT
# ==========================

if __name__ == "__main__":
    app.run(debug=True)