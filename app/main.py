from app.agents.nlu_agent import NLUAgent
from app.agents.planner_agent import PlannerAgent
from app.agents.executor_agent import ExecutorAgent
from app.agents.verifier_agent import VerifierAgent
from app.agents.analyst_agent import AnalystAgent
from app.tools.db import Database


nlu_agent = NLUAgent()
planner_agent = PlannerAgent()
executor_agent = ExecutorAgent()
verifier_agent = VerifierAgent()
analyst_agent = AnalystAgent()
db = Database()


def run_query_pipeline(user_query: str):
    # 1. Intent understanding
    intent = nlu_agent.parse(user_query)

    # 2. Query planning
    plan = planner_agent.create_plan(intent)

    # 3. SQL generation
    sql = executor_agent.generate_sql(plan)

    # 4. Execution
    result = db.execute(sql)

    # 5. Verification + self-repair
    if not verifier_agent.validate(result):
        sql = executor_agent.refine(sql)
        result = db.execute(sql)

    # 6. Analysis
    insight = analyst_agent.analyze(result)

    return insight


if __name__ == "__main__":
    query = "最近30天用户增长趋势"
    print(run_query_pipeline(query))
