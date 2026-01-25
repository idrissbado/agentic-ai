"""
QA Agent - Vérifie la qualité et la cohérence des données et des dashboards.
"""
class QAAgent:
    def __init__(self):
        pass

    def check(self, df):
        issues = []
        if df.isnull().any().any():
            issues.append("Présence de valeurs manquantes")
        if df.duplicated().any():
            issues.append("Présence de doublons")
        return issues
