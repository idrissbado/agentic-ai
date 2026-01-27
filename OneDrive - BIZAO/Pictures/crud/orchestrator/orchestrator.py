# Orchestrator
from agents.planner_agent import PlannerAgent
from agents.data_agent import DataAgent
from agents.analytics_agent import AnalyticsAgent
from agents.qa_agent import QAAgent
from agents.visualization_agent import VisualizationAgent
from agents.integration_agent import IntegrationAgent

class Orchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.data = DataAgent()
        self.analytics = AnalyticsAgent()
        self.qa = QAAgent()
        self.visualization = VisualizationAgent()
        self.integration = IntegrationAgent()

    def run(self, task, source, platform):
        plan = self.planner.plan(task)
        data = self.data.extract(source)
        analysis = self.analytics.analyze(data)
        qa = self.qa.check(data)
        # Visualization expects a file path, but analytics/qa expect DataFrame
        viz = self.visualization.visualize(source)
        integration = self.integration.integrate(platform)
        return {
            "plan": plan,
            "data": str(data) if not hasattr(data, 'to_dict') else data.head().to_dict(),
            "analysis": analysis,
            "qa": qa,
            "viz": viz,
            "integration": integration
        }
