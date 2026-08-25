import mysql.connector


# ==========================
# CONNEXION À MYSQL
# ==========================

def get_db_connection():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="invoiceme"
    )

    return connection


# ==========================
# INITIALISATION
# ==========================

def init_db():

    connection = get_db_connection()

    cursor = connection.cursor()

    # Vérifier que les tables existent
    cursor.execute("SHOW TABLES")

    tables = cursor.fetchall()

    print("Tables disponibles :", tables)

    cursor.close()
    connection.close()