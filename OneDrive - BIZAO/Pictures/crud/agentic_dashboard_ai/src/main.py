"""
main.py - Point d'entrée de l'Agentic Dashboard AI
Auteur : Idriss Bado
"""

from dashboard_agent import DashboardAgent
import sys
import os

def main():
    # Usage : python main.py [chemin_vers_fichier_donnees]
    if len(sys.argv) < 2:
        # Par défaut, utiliser le jeu de données exemple
        data_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../data/exemple.csv'))
        print(f"Aucun fichier de données spécifié. Utilisation du jeu d'exemple : {data_path}")
    else:
        data_path = sys.argv[1]
        if not os.path.exists(data_path):
            print(f"Fichier non trouvé : {data_path}")
            sys.exit(1)
    agent = DashboardAgent()
    agent.generate_dashboard(data_path)

if __name__ == "__main__":
    main()
