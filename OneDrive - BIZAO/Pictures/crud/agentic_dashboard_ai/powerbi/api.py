"""
Power BI API - Fonctions pour créer datasets, rapports, dashboards, etc.
"""
import requests

class PowerBIAgent:
    def __init__(self, access_token, group_id):
        self.access_token = access_token
        self.group_id = group_id
        self.base_url = f"https://api.powerbi.com/v1.0/myorg/groups/{group_id}"
        self.headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }

    def create_dataset(self, dataset_json):
        url = f"{self.base_url}/datasets"
        resp = requests.post(url, headers=self.headers, json=dataset_json)
        resp.raise_for_status()
        return resp.json()

    # Ajoutez ici d'autres méthodes pour push rows, créer rapports, dashboards, etc.
