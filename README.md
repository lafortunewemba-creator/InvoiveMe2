InvoiceMe

Application web de gestion de factures

InvoiceMe est une application web développée avec Python et Flask permettant aux utilisateurs de créer et gérer leurs factures de manière simple et professionnelle.

L'application permet notamment de créer des factures, enregistrer les informations des clients, ajouter des produits ou services, suivre les paiements et imprimer les factures.

---

1. Présentation du projet

InvoiceMe a été conçu pour faciliter la gestion de la facturation des travailleurs indépendants, petites entreprises et prestataires de services.

L'objectif principal est de proposer une application simple permettant de :

- créer des factures professionnelles ;
- enregistrer les informations des clients ;
- ajouter plusieurs produits ou services à une facture ;
- calculer automatiquement les montants ;
- enregistrer les paiements ;
- suivre les montants déjà encaissés ;
- connaître le reste à payer ;
- enregistrer les informations bancaires ;
- consulter une facture ;
- imprimer une facture ;
- utiliser l'application en français ou en anglais ;
- utiliser l'application en mode clair ou sombre.

---

2. Technologies utilisées

Backend

- Python
- Flask
- SQLite
- Jinja2
- Werkzeug

Frontend

- HTML5
- CSS3
- JavaScript

Base de données

L'application utilise SQLite pour stocker les informations.

SQLite est adapté à ce type de projet car il fonctionne avec un fichier de base de données sans nécessiter l'installation d'un serveur de base de données séparé.

---

3. Fonctionnalités principales

3.1 Création de compte

L'utilisateur peut créer un compte avec :

- son nom complet ;
- son adresse email ;
- son mot de passe.

Le mot de passe est protégé avant son enregistrement dans la base de données.

---

3.2 Connexion

L'utilisateur peut se connecter à son espace InvoiceMe avec :

- son adresse email ;
- son mot de passe.

Une session Flask permet ensuite de maintenir l'utilisateur connecté.

---

3.3 Déconnexion

L'utilisateur peut se déconnecter de son compte grâce au bouton Déconnexion.

---

3.4 Tableau de bord

Le tableau de bord permet à l'utilisateur d'accéder rapidement aux différentes fonctionnalités de l'application.

Il peut notamment :

- créer une nouvelle facture ;
- consulter ses factures ;
- suivre les paiements ;
- accéder aux informations importantes de ses factures.

---

4. Gestion des factures

InvoiceMe permet de créer une facture professionnelle.

Une facture peut contenir :

Informations du client

- Nom du client
- Téléphone
- Email
- Adresse

Informations de la facture

- Numéro de facture
- Date de facturation
- Date d'échéance
- Objet de la facture

Produits et services

L'utilisateur peut ajouter plusieurs éléments avec :

- désignation ;
- quantité ;
- prix unitaire ;
- montant.

Le montant de chaque élément est calculé à partir de la quantité et du prix unitaire.

---

5. Calcul de la facture

L'application affiche différents montants :

- Sous-total
- Remise
- TVA
- Total à payer

Le total permet à l'utilisateur de connaître le montant final de la facture.

---

6. Informations bancaires

InvoiceMe permet également d'ajouter des informations bancaires à la facture.

Les informations pouvant être affichées sont notamment :

- Nom de la banque
- Titulaire du compte
- Numéro de compte
- IBAN
- Code SWIFT / BIC

Ces informations peuvent apparaître dans la version destinée à l'impression de la facture.

---

7. Gestion des paiements

L'application permet d'enregistrer les paiements effectués par un client.

Pour chaque facture, l'utilisateur peut consulter :

- le total de la facture ;
- le total déjà encaissé ;
- le montant restant à payer ;
- l'historique des paiements.

Une facture peut avoir plusieurs états :

- Payée
- Partiellement payée
- Impayée

---

8. Historique des paiements

Lorsqu'un paiement est enregistré, il est associé à la facture concernée.

L'application peut alors afficher :

- la date du paiement ;
- le montant payé.

Cela permet de suivre facilement les paiements effectués pour chaque facture.

---

9. Impression des factures

InvoiceMe possède une version spécialement conçue pour l'impression.

La facture imprimée contient notamment :

- le logo InvoiceMe ;
- le nom InvoiceMe ;
- le numéro de facture ;
- les informations du client ;
- les informations de facturation ;
- l'objet ;
- les produits ou services ;
- les quantités ;
- les prix unitaires ;
- les montants ;
- le sous-total ;
- la remise ;
- la TVA ;
- le total ;
- les montants encaissés ;
- le reste à payer ;
- les informations bancaires ;
- les conditions ;
- les informations de paiement ;
- la signature autorisée.

L'impression est contrôlée grâce aux règles CSS "@media print".

---

10. Traduction français / anglais

L'application possède un système de traduction intégré avec deux langues :

- 🇫🇷 Français
- 🇬🇧 English

La traduction est gérée dans le fichier :

static/js/app.js

Les textes HTML utilisent des attributs comme :

data-i18n="view.client"

JavaScript recherche ensuite la traduction correspondante et remplace automatiquement le texte affiché.

Le choix de la langue est enregistré dans :

localStorage

Ainsi, la langue sélectionnée peut être conservée lorsque l'utilisateur navigue dans l'application.

Le système permet de traduire les éléments tels que :

- titres "<h1>", "<h2>", "<h3>" ;
- paragraphes "<p>" ;
- textes "<span>" ;
- boutons ;
- liens ;
- labels ;
- messages ;
- statuts des factures ;
- textes de la facture imprimable ;
- placeholders des champs.

---

11. Mode clair / mode sombre

InvoiceMe possède également un système de thème permettant de choisir entre :

- ☀️ Mode clair
- 🌙 Mode sombre

Le changement est effectué avec JavaScript.

Le thème sélectionné est enregistré dans :

localStorage

La classe CSS utilisée pour le mode sombre est :

.dark-mode

Le JavaScript ajoute ou retire cette classe sur le "<body>".

Le CSS peut alors modifier automatiquement l'apparence de différentes parties de l'application.

---

12. Organisation du projet

Une organisation typique du projet InvoiceMe est la suivante :

InvoiceMe/
│
├── app.py
├── database.py
├── invoiceme.db
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── new_invoice.html
│   └── view.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── app.js
│
└── README.md

«Les noms exacts des fichiers peuvent varier selon l'organisation actuelle du projet.»

---

13. Rôle des principaux fichiers

"app.py"

C'est le fichier principal du serveur Flask.

Il contient notamment les routes permettant de :

- afficher les pages ;
- créer un compte ;
- connecter un utilisateur ;
- déconnecter un utilisateur ;
- afficher le dashboard ;
- créer une facture ;
- consulter une facture ;
- enregistrer un paiement.

---

"database.py"

Ce fichier permet de gérer la connexion à la base de données SQLite.

Il contient notamment la fonction :

get_db_connection()

qui permet d'établir une connexion avec :

invoiceme.db

---

"invoiceme.db"

Il s'agit de la base de données SQLite de l'application.

Elle contient les informations nécessaires au fonctionnement de l'application, notamment les utilisateurs, les factures, les éléments des factures et les paiements selon les tables définies dans le projet.

---

"templates/"

Ce dossier contient les pages HTML utilisées par Flask.

Les fichiers HTML utilisent Jinja2 pour afficher dynamiquement les informations provenant de Python et de la base de données.

Exemple :

{{ invoice.client_name }}

permet d'afficher le nom du client associé à la facture.

---

"static/css/style.css"

Ce fichier contient le design de l'application.

Il gère notamment :

- les couleurs ;
- les boutons ;
- les formulaires ;
- les cartes ;
- le dashboard ;
- les factures ;
- le mode sombre ;
- la version imprimable ;
- la mise en page A4 lors de l'impression.

---

"static/js/app.js"

Ce fichier contient les fonctionnalités JavaScript de l'application.

Il gère notamment :

- la traduction français/anglais ;
- le changement de langue ;
- la mémorisation de la langue ;
- le mode sombre ;
- le mode clair ;
- le bouton du thème ;
- la traduction des statuts dynamiques ;
- la traduction des placeholders.

---

14. Fonctionnement général

Le fonctionnement de l'application peut être résumé ainsi :

Utilisateur
     │
     ▼
Création de compte / Connexion
     │
     ▼
Tableau de bord
     │
     ├──────────────► Nouvelle facture
     │                    │
     │                    ▼
     │             Informations client
     │                    │
     │                    ▼
     │             Informations facture
     │                    │
     │                    ▼
     │             Produits / Services
     │                    │
     │                    ▼
     │             Calcul des montants
     │                    │
     │                    ▼
     │             Informations bancaires
     │                    │
     │                    ▼
     │                Facture
     │
     └──────────────► Suivi des paiements
                          │
                          ▼
                    Total encaissé
                          │
                          ▼
                     Reste à payer

---

15. Sécurité

L'application utilise Flask pour gérer les sessions utilisateur.

Les mots de passe ne doivent pas être enregistrés directement en clair dans la base de données.

Le projet utilise notamment les fonctions de Werkzeug :

generate_password_hash()

et :

check_password_hash()

La première permet de protéger le mot de passe avant son stockage et la seconde permet de vérifier le mot de passe lors de la connexion.

La clé secrète Flask doit également être conservée de manière sécurisée et ne doit pas être publiée dans un dépôt public.

---

16. Installation du projet

Étape 1 : installer Python

Installer Python sur l'ordinateur.

Vérifier ensuite son installation :

python --version

ou :

py --version

---

Étape 2 : ouvrir le projet

Ouvrir le dossier InvoiceMe avec Visual Studio Code.

---

Étape 3 : créer un environnement virtuel

Dans le terminal :

python -m venv venv

Sous Windows :

venv\Scripts\activate

---

Étape 4 : installer Flask

Installer Flask avec :

pip install flask

Si le projet utilise d'autres bibliothèques Python, elles doivent également être installées.

---

17. Lancement de l'application

Depuis le dossier principal du projet :

python app.py

Flask démarre alors le serveur local.

L'application peut ensuite être ouverte dans un navigateur avec l'adresse locale indiquée par Flask, généralement :

http://127.0.0.1:5000

---

18. Utilisation

Créer un compte

1. Ouvrir InvoiceMe.
2. Cliquer sur Créer un compte.
3. Entrer le nom complet.
4. Entrer l'adresse email.
5. Entrer le mot de passe.
6. Valider l'inscription.

Se connecter

1. Cliquer sur Se connecter.
2. Entrer son email.
3. Entrer son mot de passe.
4. Accéder au tableau de bord.

Créer une facture

1. Cliquer sur Nouvelle facture.
2. Entrer les informations du client.
3. Renseigner les informations de la facture.
4. Ajouter les produits ou services.
5. Ajouter les informations bancaires si nécessaire.
6. Vérifier les montants.
7. Enregistrer la facture.

Enregistrer un paiement

1. Ouvrir une facture.
2. Aller dans la section paiement.
3. Entrer le montant payé.
4. Cliquer sur Enregistrer le paiement.
5. Le montant encaissé et le reste à payer sont ensuite mis à jour.

Imprimer une facture

1. Ouvrir la facture.
2. Cliquer sur Imprimer.
3. Le navigateur ouvre l'interface d'impression.
4. Sélectionner l'imprimante ou l'option d'enregistrement PDF.

---

19. Langues disponibles

InvoiceMe est actuellement disponible en :

Langue| Code
🇫🇷 Français| "fr"
🇬🇧 Anglais| "en"

La langue est conservée dans le navigateur avec :

localStorage

---

20. Thèmes disponibles

Thème| Valeur
☀️ Clair| "light"
🌙 Sombre| "dark"

Le thème est également conservé avec :

localStorage

---

21. Avantages du projet

InvoiceMe présente plusieurs avantages :

- interface simple ;
- gestion centralisée des factures ;
- suivi des paiements ;
- calcul des montants ;
- gestion des informations bancaires ;
- impression professionnelle ;
- traduction français/anglais ;
- mode sombre et clair ;
- utilisation d'une base de données SQLite ;
- authentification des utilisateurs ;
- application accessible depuis un navigateur.

---

22. Limites actuelles

Comme tout projet en développement, InvoiceMe peut encore être amélioré.

Des fonctionnalités supplémentaires pourraient être ajoutées dans les futures versions, par exemple :

- modification des factures existantes ;
- suppression contrôlée des factures ;
- recherche avancée ;
- filtrage des factures ;
- export automatique en PDF ;
- envoi des factures par email ;
- statistiques détaillées ;
- gestion de plusieurs devises ;
- gestion de plusieurs profils d'entreprise ;
- système de rappels automatiques ;
- amélioration des tests automatisés.

---

23. Architecture technique

Le projet suit une architecture basée sur la séparation entre :

Frontend
   │
   ├── HTML
   ├── CSS
   └── JavaScript
        │
        ▼
Backend
   │
   └── Flask / Python
        │
        ▼
Base de données
   │
   └── SQLite

Flask reçoit les requêtes provenant du navigateur, traite les données avec Python et communique avec la base SQLite avant de renvoyer les pages HTML générées avec Jinja2.

---

24. Objectif final

L'objectif d'InvoiceMe est de fournir une solution de facturation simple, moderne et accessible permettant à un utilisateur de gérer son activité sans avoir besoin d'un logiciel de facturation complexe.

L'application réunit dans une seule interface la création des factures, la gestion des clients, le suivi des paiements, les informations bancaires, l'impression des factures ainsi que la personnalisation de l'interface avec plusieurs langues et plusieurs thèmes.

---

25. Auteur

Projet : InvoiceMe

Technologies principales :

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- Jinja2

---

26. Licence

Ce projet est un projet académique/personnel destiné à l'apprentissage et au développement d'une application web de gestion de factures.