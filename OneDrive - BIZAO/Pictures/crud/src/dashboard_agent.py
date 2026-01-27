
from orchestrator.orchestrator import Orchestrator

class DashboardAgent:
    def __init__(self):
        self.orchestrator = Orchestrator()

    def run(self, task, source, platform):
        print(f"\n[Agentic Dashboard] Generating dashboard for task: '{task}' on platform: '{platform}' from source: '{source}'\n")
        result = self.orchestrator.run(task, source, platform)
        print("--- Dashboard Generation Result ---")
        import pprint
        pp = pprint.PrettyPrinter(indent=2)
        for k, v in result.items():
            print(f"{k}:")
            if isinstance(v, (list, dict)):
                pp.pprint(v)
            else:
                print(f"  {v}")
        print("\nDashboard generation complete!\n")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Agentic Dashboard CLI")
    parser.add_argument('--task', type=str, required=True, help='Dashboard task (e.g., sales analysis)')
    parser.add_argument('--source', type=str, required=True, help='Data source (e.g., data/exemple.csv)')
    parser.add_argument('--platform', type=str, required=True, help='Target BI platform (e.g., powerbi)')
    args = parser.parse_args()
    agent = DashboardAgent()
    agent.run(args.task, args.source, args.platform)
