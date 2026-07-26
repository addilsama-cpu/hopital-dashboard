import pandas as pd
from translations import SERVICES_FR, ROLES_FR, EVENTS_FR, traduire_colonne

patients = pd.read_csv("data/patients.csv")
services_weekly = pd.read_csv("data/services_weekly.csv")
staff = pd.read_csv("data/staff.csv")
staff_schedule = pd.read_csv("data/staff_schedule.csv")

patients["arrival_date"] = pd.to_datetime(patients["arrival_date"])
patients["departure_date"] = pd.to_datetime(patients["departure_date"])
patients["length_of_stay"] = (patients["departure_date"] - patients["arrival_date"]).dt.days

services_weekly["occupancy_rate"] = (
    services_weekly["patients_admitted"] / services_weekly["available_beds"]
).round(2)
services_weekly["refusal_rate"] = (
    services_weekly["patients_refused"] / services_weekly["patients_request"]
).round(2)

patients["service_fr"] = traduire_colonne(patients, "service", SERVICES_FR)
services_weekly["service_fr"] = traduire_colonne(services_weekly, "service", SERVICES_FR)
services_weekly["event_fr"] = traduire_colonne(services_weekly, "event", EVENTS_FR)

print(services_weekly.head())
print("\nValeurs NaN dans service_fr :", services_weekly["service_fr"].isna().sum())
print("Valeurs NaN dans event_fr :", services_weekly["event_fr"].isna().sum())