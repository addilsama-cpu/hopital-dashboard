import streamlit as st
import pandas as pd
import plotly.express as px
PALETTE_SANTE = ["#2C7A7B", "#4A9B9E", "#68B7BA", "#F6AD55", "#C05746"]
from translations import SERVICES_FR, ROLES_FR, EVENTS_FR, COLONNES_FR, traduire_colonne

# Configuration de la page (doit être la 1ère commande Streamlit du fichier)
st.set_page_config(
    page_title="Dashboard Centre de Santé",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Dashboard de gestion d'un centre de santé")
st.markdown("Analyse du flux de patients, de l'occupation des lits et du personnel.")

# Bloc de code pour charger les données avec mise en cache
@st.cache_data
def charger_donnees():
    patients = pd.read_csv("data/patients.csv")
    services_weekly = pd.read_csv("data/services_weekly.csv")
    staff = pd.read_csv("data/staff.csv")
    staff_schedule = pd.read_csv("data/staff_schedule.csv")

    # Conversion des dates
    patients["arrival_date"] = pd.to_datetime(patients["arrival_date"])
    patients["departure_date"] = pd.to_datetime(patients["departure_date"])

    return patients, services_weekly, staff, staff_schedule

patients, services_weekly, staff, staff_schedule = charger_donnees()

# Features engeniering: (KPIs calcules à partir des données brutes)
# --- Niveau patient : durée de séjour ---
patients["length_of_stay"] = (patients["departure_date"] - patients["arrival_date"]).dt.days

# --- Niveau opérationnel : taux d'occupation et de refus ---
services_weekly["occupancy_rate"] = (
    services_weekly["patients_admitted"] / services_weekly["available_beds"]
).round(2)
services_weekly["refusal_rate"] = (
    services_weekly["patients_refused"] / services_weekly["patients_request"]
).round(2)

# --- Colonnes traduites pour l'affichage (on garde les colonnes brutes pour les calculs) ---
patients["service_fr"] = traduire_colonne(patients, "service", SERVICES_FR)
services_weekly["service_fr"] = traduire_colonne(services_weekly, "service", SERVICES_FR)
services_weekly["event_fr"] = traduire_colonne(services_weekly, "event", EVENTS_FR)
staff["role_fr"] = traduire_colonne(staff, "role", ROLES_FR)
staff_schedule["role_fr"] = traduire_colonne(staff_schedule, "role", ROLES_FR)

# --- Bloc 4 : Sidebar avec filtres ---
st.sidebar.header("🔎 Filtres")

services_disponibles = sorted(services_weekly["service_fr"].unique())
services_selectionnes = st.sidebar.multiselect(
    "Service(s)",
    options=services_disponibles,
    default=services_disponibles  # tous sélectionnés par défaut
)

mois_disponibles = sorted(services_weekly["month"].unique())
mois_selectionnes = st.sidebar.multiselect(
    "Mois",
    options=mois_disponibles,
    default=mois_disponibles
)

# Application des filtres sur une copie des données
services_weekly_filtre = services_weekly[
    (services_weekly["service_fr"].isin(services_selectionnes)) &
    (services_weekly["month"].isin(mois_selectionnes))
]

st.sidebar.markdown(f"**{len(services_weekly_filtre)}** lignes sélectionnées sur {len(services_weekly)}")

# --- Bloc 5 : KPIs principaux ---
st.markdown("---")
st.subheader("📊 Indicateurs clés")

col1, col2, col3, col4 = st.columns(4)

taux_occupation_moyen = services_weekly_filtre["occupancy_rate"].mean()
taux_refus_moyen = services_weekly_filtre["refusal_rate"].mean()
satisfaction_moyenne = services_weekly_filtre["patient_satisfaction"].mean()
moral_moyen = services_weekly_filtre["staff_morale"].mean()

col1.metric("🛏️ Taux d'occupation moyen", f"{taux_occupation_moyen:.0%}")
col2.metric("🚫 Taux de refus moyen", f"{taux_refus_moyen:.0%}")
col3.metric("😊 Satisfaction patients", f"{satisfaction_moyenne:.0f} / 100")
col4.metric("👥 Moral du personnel", f"{moral_moyen:.0f} / 100")

# --- Bloc 6 : Graphiques ---
st.markdown("---")
st.subheader("📈 Évolution et comparaisons")

# Graphique 1 : évolution du taux d'occupation et de refus dans le temps
col_g1, col_g2 = st.columns(2)

with col_g1:
    evolution = services_weekly_filtre.groupby("week")[["occupancy_rate", "refusal_rate"]].mean().reset_index()
    fig1 = px.line(
    evolution, x="week", y=["occupancy_rate", "refusal_rate"],
    labels={"week": "Semaine", "value": "Taux", "variable": "Indicateur"},
    title="Évolution du taux d'occupation et de refus",
    color_discrete_sequence=PALETTE_SANTE
)
    st.plotly_chart(fig1, use_container_width=True)

with col_g2:
    comparaison_services = services_weekly_filtre.groupby("service_fr")[["occupancy_rate", "refusal_rate"]].mean().reset_index()
    fig2 = px.bar(
    comparaison_services, x="service_fr", y=["occupancy_rate", "refusal_rate"],
    barmode="group",
    labels={"service_fr": "Service", "value": "Taux moyen", "variable": "Indicateur"},
    title="Occupation et refus par service",
    color_discrete_sequence=PALETTE_SANTE
)
    st.plotly_chart(fig2, use_container_width=True)

# Graphique 2 : satisfaction patients par service (durée de séjour incluse)
col_g3, col_g4 = st.columns(2)

with col_g3:
    fig3 = px.box(
    patients, x="service_fr", y="satisfaction",
    labels={"service_fr": "Service", "satisfaction": "Satisfaction"},
    title="Distribution de la satisfaction des patients par service",
    color_discrete_sequence=PALETTE_SANTE
)
    st.plotly_chart(fig3, use_container_width=True)

with col_g4:
    fig4 = px.scatter(
    services_weekly_filtre, x="staff_morale", y="refusal_rate", color="service_fr",
    labels={"staff_morale": "Moral du personnel", "refusal_rate": "Taux de refus", "service_fr": "Service"},
    title="Moral du personnel vs taux de refus",
    color_discrete_sequence=PALETTE_SANTE
)
    st.plotly_chart(fig4, use_container_width=True)

# Graphique 3 : impact des événements (grippe, grève, don) sur la demande
st.markdown("### Impact des événements sur la demande de patients")
demande_par_evenement = services_weekly_filtre.groupby("event_fr")["patients_request"].mean().reset_index()
fig5 = px.bar(
    demande_par_evenement, x="event_fr", y="patients_request",
    labels={"event_fr": "Événement", "patients_request": "Demandes moyennes"},
    title="Demande moyenne de patients selon l'événement de la semaine",
    color_discrete_sequence=PALETTE_SANTE
)
st.plotly_chart(fig5, use_container_width=True)