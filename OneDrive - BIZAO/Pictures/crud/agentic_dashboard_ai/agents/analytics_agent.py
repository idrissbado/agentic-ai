"""
Analytics Agent - Calcule les KPIs, tendances, et effectue l'analyse statistique.
"""
import pandas as pd

class AnalyticsAgent:
    def __init__(self):
        pass

    def compute_kpis(self, df):
        # Exemple : total, moyenne, croissance
        kpis = {}
        if 'sales' in df.columns:
            kpis['total_sales'] = df['sales'].sum()
            kpis['avg_sales'] = df['sales'].mean()
        if 'profit' in df.columns:
            kpis['total_profit'] = df['profit'].sum()
        return kpis
