# Orchestrator - Coordination des agents pour Autonomous BI



import yaml
from agents.planner_agent import PlannerAgent
from agents.data_agent import DataAgent
from agents.analytics_agent import AnalyticsAgent
from agents.visualization_agent import VisualizationAgent
from agents.qa_agent import QAAgent
from agents.integration_agent import IntegrationAgent
from powerbi.auth import PowerBIAuth
from powerbi.api import PowerBIAgent

# Chargement de la configuration YAML
CONFIG_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '../config.yaml'))
with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
    config = yaml.safe_load(f)

TENANT_ID = config['azure']['tenant_id']
CLIENT_ID = config['azure']['client_id']
CLIENT_SECRET = config['azure']['client_secret']
GROUP_ID = config['azure']['group_id']



class Orchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.data_agent = DataAgent()
        self.analytics = AnalyticsAgent()
        self.visualization = VisualizationAgent()
        self.qa = QAAgent()
        self.integration = IntegrationAgent()
        self.powerbi_auth = PowerBIAuth(TENANT_ID, CLIENT_ID, CLIENT_SECRET)
        self.powerbi_agent = None

    def run(self, user_request, data_path=None):
        # 1. Planification
        plan = self.planner.plan(user_request)
        # 2. Extraction des données
        # Utilisation du chemin de données depuis config.yaml si non fourni
        if not data_path:
            data_type = config['data']['type']
            if data_type == 'csv':
                data_path = config['data']['path']
            # Extension possible : Excel, SQL, etc.
        df = self.data_agent.load_data(data_path)
        # 3. Analyse
        kpis = self.analytics.compute_kpis(df)
        # 4. QA
        issues = self.qa.check(df)
        if issues:
            print("Problèmes détectés :", issues)
        # 5. Visualisation
        schema = self.visualization.generate_powerbi_schema(kpis)
        # 6. Authentification et création Power BI
        token = self.powerbi_auth.get_token()
        self.powerbi_agent = PowerBIAgent(token, GROUP_ID)
        # 7. Création du dataset (exemple)
        # dataset_json = ... (à générer selon vos besoins)
        # self.powerbi_agent.create_dataset(dataset_json)

        # 8. Automatisation des intégrations BI depuis config.yaml
        dashboards_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../dashboards'))
        json_path = os.path.join(dashboards_dir, 'exported_data.json')
        csv_path = os.path.join(dashboards_dir, 'exported_data.csv')
        integrations = config.get('integrations', {})
        if integrations.get('nextjs_public_dir'):
            self.integration.publish_to_nextjs(json_path, integrations['nextjs_public_dir'])
        if integrations.get('metabase_import_dir'):
            self.integration.publish_to_metabase(csv_path, integrations['metabase_import_dir'])
        if integrations.get('looker_gdrive_folder'):
            self.integration.publish_to_looker(csv_path, integrations['looker_gdrive_folder'])

        print("Orchestration terminée.")


# Exemple d'utilisation
if __name__ == "__main__":
    orchestrator = Orchestrator()
    orchestrator.run(
        user_request="Créer un dashboard des ventes par région avec tendances mensuelles"
    )
