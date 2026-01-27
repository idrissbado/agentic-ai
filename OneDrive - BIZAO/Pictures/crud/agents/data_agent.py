
import os
import pandas as pd
import sqlite3

class DataAgent:
    def extract(self, source):
        """
        Extracts data from CSV, Excel, or SQLite database.
        Returns a pandas DataFrame or error message.
        """
        if not os.path.exists(source):
            return f"Data source not found: {source}"
        try:
            if source.endswith('.csv'):
                df = pd.read_csv(source)
            elif source.endswith('.xlsx'):
                df = pd.read_excel(source)
            elif source.endswith('.db') or source.endswith('.sqlite3'):
                conn = sqlite3.connect(source)
                # For demo, extract all tables
                tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table';", conn)
                if tables.empty:
                    return "No tables found in database."
                table = tables.iloc[0,0]
                df = pd.read_sql(f"SELECT * FROM {table}", conn)
                conn.close()
            else:
                return "Unsupported file type. Use .csv, .xlsx, or .db/.sqlite3."
            return df
        except Exception as e:
            return f"Failed to extract data: {e}"
