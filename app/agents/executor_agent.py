class ExecutorAgent:

    def generate_sql(self, plan: dict) -> str:
        # Mock LLM-generated SQL.
        return "SELECT date, COUNT(*) FROM users GROUP BY date"

    def refine(self, sql: str) -> str:
        # Mock self-refinement.
        print("Refining SQL...")
        return sql + " LIMIT 100"
