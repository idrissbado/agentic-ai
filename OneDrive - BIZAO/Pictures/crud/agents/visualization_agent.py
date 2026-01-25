"""
Visualization Agent - Génère le schéma JSON pour Power BI (exemple simplifié).
"""
import json

class VisualizationAgent:
    def __init__(self):
        pass

    def generate_powerbi_schema(self, kpis):
        # Génère un schéma JSON minimal pour Power BI (à enrichir selon besoins)
        schema = {
            "visuals": [
                {"type": "card", "kpi": kpis.get('total_sales', 0)},
                {"type": "card", "kpi": kpis.get('total_profit', 0)}
            ]
        }
        return json.dumps(schema, indent=2)
