class PlannerAgent:

    def create_plan(self, intent: dict):
        return {
            "table": "users",
            "metrics": ["count"],
            "group_by": "date",
        }
