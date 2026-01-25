"""
Integration Agent - Automatisation de la publication des exports vers Looker, Metabase, Next.js, etc.
Auteur : Idriss Bado
"""
import shutil
import os

class IntegrationAgent:
    def publish_to_looker(self, file_path, gdrive_folder):
        # Pseudo-code : uploader le fichier sur Google Drive (API Google Drive à implémenter)
        print(f"[Looker] À uploader {file_path} vers Google Drive dossier {gdrive_folder}")
        # TODO: Intégrer Google Drive API

    def publish_to_metabase(self, file_path, metabase_folder):
        # Copier le fichier dans un dossier surveillé par Metabase
        dest = os.path.join(metabase_folder, os.path.basename(file_path))
        shutil.copy(file_path, dest)
        print(f"[Metabase] Fichier copié dans {dest}")

    def publish_to_nextjs(self, json_path, nextjs_public_dir):
        dest = os.path.join(nextjs_public_dir, os.path.basename(json_path))
        shutil.copy(json_path, dest)
        print(f"[Next.js] JSON copié dans {dest}")
