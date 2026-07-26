"""
Dictionnaires de traduction (anglais -> français) utilisés uniquement
pour l'affichage dans Streamlit. Les données brutes restent en anglais
pour les calculs (comparaisons, filtres, jointures fiables).
"""

# --- Valeurs catégorielles ---
SERVICES_FR = {
    "emergency": "Urgences",
    "surgery": "Chirurgie",
    "general_medicine": "Médecine générale",
    "ICU": "Soins intensifs",
}

ROLES_FR = {
    "doctor": "Médecin",
    "nurse": "Infirmier(ère)",
    "nursing_assistant": "Aide-soignant(e)",
}

EVENTS_FR = {
    "none": "Aucun",
    "flu": "Épidémie de grippe",
    "donation": "Journée de don",
    "strike": "Grève",
}

# --- Noms de colonnes ---
COLONNES_FR = {
    "patient_id": "ID Patient",
    "name": "Nom",
    "age": "Âge",
    "arrival_date": "Date d'arrivée",
    "departure_date": "Date de sortie",
    "service": "Service",
    "satisfaction": "Satisfaction",
    "length_of_stay": "Durée de séjour (jours)",
    "week": "Semaine",
    "month": "Mois",
    "available_beds": "Lits disponibles",
    "patients_request": "Demandes de patients",
    "patients_admitted": "Patients admis",
    "patients_refused": "Patients refusés",
    "patient_satisfaction": "Satisfaction des patients",
    "staff_morale": "Moral du personnel",
    "event": "Événement",
    "occupancy_rate": "Taux d'occupation",
    "refusal_rate": "Taux de refus",
    "staff_id": "ID Personnel",
    "staff_name": "Nom du personnel",
    "role": "Rôle",
    "present": "Présent",
}


def traduire_colonne(df, colonne, dictionnaire):
    """
    Retourne une copie de la colonne traduite selon le dictionnaire fourni.
    Utile pour afficher un DataFrame en français sans modifier les données brutes.
    """
    return df[colonne].map(dictionnaire).fillna(df[colonne])
