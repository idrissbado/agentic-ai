# Example: Metabase integration with agent exports

## 1. Using a CSV/Excel export in Metabase

1. Open Metabase (cloud or self-hosted)
2. Go to "Admin" > "Data Sources" > "Add a source"
3. Choose "CSV/Excel file" (or connect a SQL database if the agent feeds it)
4. Select the file exported by the agent (e.g. dashboards/exported_data.csv)
5. Import and name the table
6. Create your dashboards by dragging and dropping fields (sales, profit, etc.)

## 2. Advanced automation
- The agent can be extended to automatically drop exports in a folder watched by Metabase (or upload via API if available)
- For advanced needs, connect Metabase to a PostgreSQL/MySQL database fed by the agent

## 3. Automatic Metabase dashboard JSON generation (advanced option)
- The agent can generate a JSON file describing a Metabase dashboard (see official docs for format)
- This JSON can be imported via the Metabase API to automatically create dashboards

---

For any advanced integration needs, contact the author.
