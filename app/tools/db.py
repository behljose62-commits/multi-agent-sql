class Database:

    def execute(self, sql: str):
        print(f"Executing SQL: {sql}")
        # Mock data.
        return [{"date": "2024-01-01", "count": 100}]
