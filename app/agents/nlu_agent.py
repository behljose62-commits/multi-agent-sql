class NLUAgent:

    def parse(self, query: str):
        return {
            "intent": "analyze_growth",
            "time_range": "30d",
        }
