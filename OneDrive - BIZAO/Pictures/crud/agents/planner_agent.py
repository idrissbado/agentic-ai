
class PlannerAgent:
    def plan(self, task):
        """
        Generates a step-by-step plan for the dashboard task.
        """
        plan = [
            f"Understand the task: {task}",
            "Identify data sources",
            "Extract and clean data",
            "Perform analytics",
            "Generate visualizations",
            "QA and validate results",
            "Publish dashboard to target platform"
        ]
        return plan
