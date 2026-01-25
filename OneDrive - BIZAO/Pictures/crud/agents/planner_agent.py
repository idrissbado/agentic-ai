"""
Planner Agent - Décompose les requêtes utilisateur en tâches pour les sous-agents.
"""

class PlannerAgent:
    def __init__(self):
        pass

    def plan(self, user_request):
        # Exemple de décomposition simple
        return [
            {"agent": "DataAgent", "task": "Préparer les données nécessaires"},
            {"agent": "AnalyticsAgent", "task": "Calculer les KPIs et tendances"},
            {"agent": "VisualizationAgent", "task": "Générer le schéma Power BI"},
            {"agent": "PowerBIAgent", "task": "Créer le dashboard dans Power BI"},
            {"agent": "QAAgent", "task": "Vérifier la qualité des données et des visuels"}
        ]
