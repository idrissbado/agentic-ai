# Autonomous BI - Deployment & Configuration

## Prerequisites
- Python 3.9+
- Azure Service Principal (tenant_id, client_id, client_secret)
- Power BI Pro or Premium Workspace (group_id)
- Packages: pandas, requests, openpyxl

## Installation

```bash
pip install -r requirements.txt
```

Add to requirements.txt:
requests
openpyxl

## Configuration

1. Enter your Azure credentials in orchestrator/orchestrator.py:
   - TENANT_ID
   - CLIENT_ID
   - CLIENT_SECRET
   - GROUP_ID (Power BI workspace ID)

2. Place your data files in the data/ folder

## Launch

```bash
python orchestrator/orchestrator.py
```

## Architecture
- agents/: all specialized agents (planner, data, analytics, viz, QA)
- powerbi/: Power BI authentication and API
- orchestrator/: global coordination
- data/: data sources

## Extension
- Add SQL, ERP, BigQuery connectors in DataAgent
- Add Power BI API methods in powerbi/api.py
- Add advanced analytics in AnalyticsAgent

---

For any questions or contributions, contact the author: Idriss Bado
