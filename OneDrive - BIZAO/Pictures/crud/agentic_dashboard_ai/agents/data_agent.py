"""
Data Agent - Connecte et extrait les données depuis Excel, SQL, CSV, etc.
"""
import pandas as pd
import os

class DataAgent:
    def __init__(self):
        pass

    def load_data(self, source_path):
        ext = os.path.splitext(source_path)[1].lower()
        if ext == '.csv':
            return pd.read_csv(source_path)
        elif ext in ['.xls', '.xlsx']:
            return pd.read_excel(source_path)
        else:
            raise ValueError(f"Format non supporté : {ext}")
