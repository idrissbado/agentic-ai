# Quick Integration with Power BI, Tableau, Google Data Studio

## 1. Power BI

### Importing Data
- Open Power BI Desktop
- Click "Get Data" > "Text/CSV", "Excel" or "JSON"
- Select the exported file from the `dashboards/` folder (e.g. `exported_data.csv`)
- Load the data and create your visuals (histograms, line charts, pie charts, KPIs)

### Power Query Script (optional)
You can automate cleaning or transformation with this Power Query script:

```powerquery
let
    Source = Csv.Document(File.Contents("[Full path]/exported_data.csv"),[Delimiter=",", Columns=4, Encoding=65001, QuoteStyle=QuoteStyle.None]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true])
    // Add your transformation steps here
in
    PromotedHeaders
```

## 2. Tableau

### Importing Data
- Open Tableau Desktop
- Click "File" > "Open" > select the CSV, Excel or JSON file in `dashboards/`
- Drag and drop fields to create your dashboards

## 3. Google Data Studio (Looker Studio)

### Importing Data
- Create a new report
- Add a data source > "Uploaded file" > import the exported CSV or Excel
- Build your charts and dynamic tables

---

## Advanced Automation Tips
- Use JSON files for API integrations or no-code tools
- Excel files are compatible with most BI platforms
- Power Query or Python scripts can be generated for automated transformation

## Automatic Script Generation (Python example for Power BI/Tableau)

```python
import pandas as pd
# Load exported data
path = 'dashboards/exported_data.csv'
df = pd.read_csv(path)
# Custom cleaning or transformation
df['profit_margin'] = df['profit'] / df['sales']
df.to_csv('dashboards/cleaned_data.csv', index=False)
```

---

For advanced integration questions, contact the author: Idriss Bado
