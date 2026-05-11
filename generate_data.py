from faker import Faker
import pandas as pd
import random
from sqlalchemy import create_engine

fake = Faker()

# Connexion PostgreSQL
engine = create_engine("postgresql+psycopg2://m:1234@localhost:5432/clinique_db")

# ---------------------
# 1. PATIENTS
# ---------------------
patients = []
for i in range(200):
    patients.append({
        "nom": fake.name(),
        "age": random.randint(1, 90),
        "sexe": random.choice(["M", "F"]),
        "ville": fake.city()
    })

df_patients = pd.DataFrame(patients)
df_patients.to_sql("patients", engine, if_exists="append", index=False)

# ---------------------
# 2. MEDECINS
# ---------------------
specialites = ["Cardiologie", "Pédiatrie", "Généraliste", "Dermatologie"]

medecins = []
for i in range(10):
    medecins.append({
        "nom": fake.name(),
        "specialite": random.choice(specialites)
    })

df_medecins = pd.DataFrame(medecins)
df_medecins.to_sql("medecins", engine, if_exists="append", index=False)

# ---------------------
# 3. VISITES
# ---------------------
visites = []
for i in range(500):
    visites.append({
        "patient_id": random.randint(1, 200),
        "medecin_id": random.randint(1, 10),
        "date_visite": fake.date_between(start_date='-1y', end_date='today'),
        "diagnostic": fake.word()
    })

df_visites = pd.DataFrame(visites)
df_visites.to_sql("visites", engine, if_exists="append", index=False)

# ---------------------
# 4. FACTURES
# ---------------------
factures = []
for i in range(500):
    factures.append({
        "visite_id": i + 1,
        "montant": random.randint(10, 200),
        "statut": random.choice(["payé", "impayé"])
    })

df_factures = pd.DataFrame(factures)
df_factures.to_sql("factures", engine, if_exists="append", index=False)

print("✅ Données générées avec succès !")

