class VerifierAgent:

    def validate(self, result) -> bool:
        if result is None or len(result) == 0:
            return False
        return True
