
class PlannerAgent:
    """
    Plans the workflow for dashboard generation and analytics tasks.
    """
    def plan(self, task):
        """
        Generates a step-by-step plan for the dashboard task.
        Args:
            task (str): The dashboard or analytics task to plan for.
        Returns:
            list: Ordered list of steps to accomplish the task.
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
