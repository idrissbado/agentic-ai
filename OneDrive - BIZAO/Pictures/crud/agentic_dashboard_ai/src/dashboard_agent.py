
"""
dashboard_agent.py - Main agent for dashboard generation
Author: Idriss Bado
"""

import pandas as pd
import matplotlib.pyplot as plt

import pandas as pd
import matplotlib.pyplot as plt

import os

class DashboardAgent:
    def __init__(self, output_dir=None):
        # Dossier de sortie pour les dashboards
        self.output_dir = output_dir or os.path.abspath(os.path.join(os.path.dirname(__file__), '../dashboards'))
        os.makedirs(self.output_dir, exist_ok=True)

    def export_data(self, df, base_name="exported_data"):
        """
        Export the DataFrame to CSV, Excel, and JSON formats for integration with any BI tool.
        """
        csv_path = os.path.join(self.output_dir, f"{base_name}.csv")
        excel_path = os.path.join(self.output_dir, f"{base_name}.xlsx")
        json_path = os.path.join(self.output_dir, f"{base_name}.json")
        df.to_csv(csv_path, index=False)
        df.to_excel(excel_path, index=False)
        df.to_json(json_path, orient="records", force_ascii=False)
        print(f"Export multi-format :\n- CSV : {csv_path}\n- Excel : {excel_path}\n- JSON : {json_path}")

    def generate_dashboard(self, data_path):
        """
        Automatically generates several charts from a CSV file.
        Exports images to the dashboards folder and data in multiple formats.
        """
        try:
            df = pd.read_csv(data_path)
        except Exception as e:
            print(f"Erreur lors du chargement des données : {e}")
            return
        print(f"Données chargées : {df.shape[0]} lignes, {df.shape[1]} colonnes.")

        # Export multi-format pour BI
        self.export_data(df)

        # Histogrammes pour chaque variable numérique
        for col in df.select_dtypes(include=['number']).columns:
            plt.figure()
            df[col].hist()
            plt.title(f"Distribution de {col}")
            plt.xlabel(col)
            plt.ylabel("Fréquence")
            plt.tight_layout()
            plt.savefig(os.path.join(self.output_dir, f"hist_{col}.png"))
            plt.close()

        # Courbes d'évolution par année si colonnes 'year' et une variable numérique
        if 'year' in df.columns:
            for col in df.select_dtypes(include=['number']).columns:
                if col != 'year':
                    plt.figure()
                    df.groupby('year')[col].sum().plot(marker='o')
                    plt.title(f"Évolution annuelle de {col}")
                    plt.xlabel("Année")
                    plt.ylabel(col)
                    plt.tight_layout()
                    plt.savefig(os.path.join(self.output_dir, f"evol_{col}.png"))
                    plt.close()

        # Camembert de répartition par catégorie si colonne 'name'
        if 'name' in df.columns and 'sales' in df.columns:
            plt.figure()
            df_group = df.groupby('name')['sales'].sum()
            df_group.plot.pie(autopct='%1.1f%%', startangle=140)
            plt.title("Répartition des ventes par catégorie")
            plt.ylabel("")
            plt.tight_layout()
            plt.savefig(os.path.join(self.output_dir, "pie_sales_by_name.png"))
            plt.close()

        print(f"Dashboards generated in {self.output_dir}")
