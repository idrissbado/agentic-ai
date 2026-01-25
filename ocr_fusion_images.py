import os
import glob
import pytesseract
from PIL import Image
import pandas as pd
import re

# Dossier courant
folder = os.getcwd()

# Extensions d'images à traiter
image_types = ['*.jpg', '*.jpeg', '*.png']

def clean_header(header):
    header = header.strip().lower()
    header = re.sub(r'[^a-z0-9_]', '_', header)
    header = re.sub(r'_+', '_', header)
    return header

def extract_table_from_text(text):
    # Découpe le texte en lignes
    lines = [l for l in text.split('\n') if l.strip()]
    # Recherche la première ligne qui ressemble à des entêtes (présence de séparateurs)
    for i, line in enumerate(lines):
        if ',' in line or '\t' in line or ';' in line:
            sep = ',' if ',' in line else ('\t' if '\t' in line else ';')
            headers = [clean_header(h) for h in re.split(r',|\t|;', line)]
            data = []
            for l in lines[i+1:]:
                row = [c.strip() for c in re.split(r',|\t|;', l)]
                if len(row) == len(headers):
                    data.append(row)
            if data:
                return pd.DataFrame(data, columns=headers)
    return None

tables = []
for ext in image_types:
    for file in glob.glob(os.path.join(folder, ext)):
        try:
            img = Image.open(file)
            text = pytesseract.image_to_string(img, lang='eng+fra')
            df = extract_table_from_text(text)
            if df is not None:
                tables.append(df)
        except Exception as e:
            print(f'Erreur avec {file}: {e}')

if tables:
    all_columns = set()
    for df in tables:
        all_columns.update(df.columns)
    all_columns = sorted(list(all_columns))
    tables = [df.reindex(columns=all_columns) for df in tables]
    result = pd.concat(tables, ignore_index=True)
    result.to_excel('donnees_images_fusionnees.xlsx', index=False)
    print('Fusion terminée : donnees_images_fusionnees.xlsx')
else:
    print('Aucun tableau détecté dans les images.')
