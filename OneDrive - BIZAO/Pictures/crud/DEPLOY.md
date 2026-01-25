# Déploiement de l'Agentic Dashboard AI

## Installation des dépendances

```bash
pip install -r requirements.txt
```

## Lancement de l'agent (mode CLI)

```bash
python src/main.py data/exemple.csv
```

Si aucun fichier n'est précisé, l'agent utilisera automatiquement le jeu d'exemple fourni.

## Structure de sortie

Les dashboards générés (graphiques PNG) seront disponibles dans le dossier `dashboards/`.

## Déploiement web (optionnel)

Pour une interface web, il est recommandé d'utiliser Streamlit ou Flask. Exemple d'intégration possible :

```python
# src/web_app.py
import streamlit as st
from dashboard_agent import DashboardAgent

st.title('Agentic Dashboard AI')
uploaded_file = st.file_uploader('Charger un fichier CSV', type='csv')
if uploaded_file:
    with open('data/uploaded.csv', 'wb') as f:
        f.write(uploaded_file.read())
    agent = DashboardAgent()
    agent.generate_dashboard('data/uploaded.csv')
    st.success('Dashboards générés dans le dossier dashboards/')
```

Installer Streamlit :
```bash
pip install streamlit
```

Lancer l'app :
```bash
streamlit run src/web_app.py
```

---

Pour toute question ou contribution, contactez l'auteur : Idriss Bado
