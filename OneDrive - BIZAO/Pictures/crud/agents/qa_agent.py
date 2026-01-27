
import pandas as pd

class QAAgent:
    def check(self, data):
        """
        Performs basic QA checks: missing values, duplicates, and data types.
        """
        if isinstance(data, pd.DataFrame):
            report = {}
            report['missing_values'] = data.isnull().sum().to_dict()
            report['duplicates'] = int(data.duplicated().sum())
            report['columns'] = {col: str(dtype) for col, dtype in data.dtypes.items()}
            return report
        return f"QA check for: {data}"
