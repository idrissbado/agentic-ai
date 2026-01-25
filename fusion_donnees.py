import os
import pandas as pd
import glob
import re

# Dossier courant
folder = os.getcwd()

# Extensions de fichiers à traiter
file_types = ['*.csv', '*.xlsx', '*.xls', '*.txt']

# Fonction pour homogénéiser les entêtes
def clean_header(header):
    header = header.strip().lower()
    header = re.sub(r'[^a-z0-9_]', '_', header)
    header = re.sub(r'_+', '_', header)
    return header

def read_file(filepath):
    ext = os.path.splitext(filepath)[1].lower()
    if ext in ['.csv', '.txt']:
        try:
            df = pd.read_csv(filepath, sep=None, engine='python')
        except Exception:
            df = pd.read_csv(filepath, sep='\t', engine='python')
    elif ext in ['.xlsx', '.xls']:
        df = pd.read_excel(filepath)
    else:
        return None
    # Nettoyer les entêtes
    df.columns = [clean_header(str(col)) for col in df.columns]
    return df

tables = []
for ext in file_types:
    for file in glob.glob(os.path.join(folder, ext)):
        df = read_file(file)
        if df is not None:
            tables.append(df)

if tables:
    # Trouver toutes les colonnes uniques
    all_columns = set()
    for df in tables:
        all_columns.update(df.columns)
    all_columns = sorted(list(all_columns))
    # Réindexer chaque DataFrame pour avoir les mêmes colonnes
    tables = [df.reindex(columns=all_columns) for df in tables]
    # Fusionner
    result = pd.concat(tables, ignore_index=True)
    # Sauvegarder
    result.to_excel('donnees_fusionnees.xlsx', index=False)
    print('Fusion terminée : donnees_fusionnees.xlsx')
else:
    print('Aucun fichier de données trouvé.')
