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
        viz = self.visualization.visualize(data)
        integration = self.integration.integrate(platform)
        return {
            "plan": plan,
            "data": data,
            "analysis": analysis,
            "qa": qa,
            "viz": viz,
            "integration": integration
        }
