
import pandas as pd

class AnalyticsAgent:
    def analyze(self, data):
        """
        Performs basic analytics (summary statistics) on the data.
        """
        if isinstance(data, pd.DataFrame):
            summary = data.describe(include='all').to_dict()
            return {"summary": summary}
        return f"Analytics for: {data}"
