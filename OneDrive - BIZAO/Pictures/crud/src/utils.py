"""
utils.py - Fonctions utilitaires pour l'Agentic Dashboard AI
Auteur : Idriss Bado
"""

import pandas as pd

def load_data(file_path):
    """Charge un fichier CSV et retourne un DataFrame pandas."""
    return pd.read_csv(file_path)
