"""
Power BI Auth - Authentification via Service Principal (Azure AD)
"""
import requests

class PowerBIAuth:
    def __init__(self, tenant_id, client_id, client_secret):
        self.tenant_id = tenant_id
        self.client_id = client_id
        self.client_secret = client_secret
        self.token = None

    def get_token(self):
        url = f"https://login.microsoftonline.com/{self.tenant_id}/oauth2/v2.0/token"
        data = {
            'grant_type': 'client_credentials',
            'client_id': self.client_id,
            'client_secret': self.client_secret,
            'scope': 'https://analysis.windows.net/powerbi/api/.default'
        }
        resp = requests.post(url, data=data)
        resp.raise_for_status()
        self.token = resp.json()['access_token']
        return self.token
