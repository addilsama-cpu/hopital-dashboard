# 🏥 Dashboard de gestion d'un centre de santé

Dashboard interactif Streamlit pour analyser le flux de patients, 
l'occupation des lits et le personnel d'un centre de santé simulé.

## 📊 Source des données
Dataset : [Hospital Beds Management](https://www.kaggle.com/datasets/jaderz/hospital-beds-management) (Kaggle)
4 tables : patients, planning hebdomadaire des services, personnel, planning du personnel.

## 🎯 Objectif de l'analyse
- Suivre le taux d'occupation et de refus par service
- Analyser la satisfaction des patients dans le temps
- Étudier le lien entre charge opérationnelle et moral du personnel

## 🛠️ Stack technique
- Python (pandas pour le traitement)
- Streamlit (interface du dashboard)
- Plotly / Matplotlib (visualisation)

## 🚀 Installation et lancement
\`\`\`bash
python -m venv .venv
source .venv/bin/activate   # ou .venv\Scripts\Activate.ps1 sous Windows
pip install -r requirements.txt
streamlit run app.py
\`\`\`

## 📈 Principaux insights

- **Système sous tension** : taux d'occupation moyen de 92% et taux de refus de 35%
  sur l'ensemble des services, signe d'une capacité proche de la saturation.
- **Les Urgences concentrent le plus de refus** parmi les 4 services, malgré une
  occupation globalement similaire aux autres — un point d'attention prioritaire
  pour une réallocation des ressources.
- **Les épidémies de grippe multiplient la demande par ~2,5** par rapport à une
  semaine normale (140 demandes vs 50-65) — un facteur prévisible qui justifierait
  une planification saisonnière des effectifs.
- **La satisfaction des patients reste stable** entre les services (médianes ~78-82),
  malgré des niveaux de pression opérationnelle différents — aucune corrélation
  nette n'a été observée entre le moral du personnel et le taux de refus sur ce
  jeu de données.

## ⚠️ Limites de l'analyse
- Dataset simulé (pas des données hospitalières réelles) — les tendances illustrent
  une méthodologie, pas un diagnostic opérationnel réel.
- Les corrélations observées ne valent pas causalité ; certaines relations
  visuellement absentes (moral / refus) ne doivent pas être sur-interprétées.

## 🤖 Note sur l'usage de l'IA
Ce projet a été développé avec l'assistance de Claude pour :
- structurer le projet (arborescence, environnement virtuel, bonnes pratiques)
- accélérer l'écriture du code Streamlit/pandas/Plotly
- déboguer les erreurs rencontrées (fichiers mal créés, imports manquants, cache Streamlit)

**Marge d'erreur et vigilance** : chaque suggestion de code a été testée et vérifiée
manuellement avant intégration (ex. vérification des `.unique()` avant traduction,
détection d'un bug de duplication de graphique). L'IA a aussi proposé une lecture
de corrélation qui a été volontairement nuancée après vérification visuelle des
graphiques, pour éviter une conclusion non fondée sur les données.