class CryptoSwitcher:
    def __init__(self, threshold=0.02):
        self.threshold = threshold
        self.current_suite = {}

    def choose(self, vehicle_id, decision):
        candidate = decision["selected_algorithm"]
        scores = decision["scores"]
        current = self.current_suite.get(vehicle_id)

        if current is None:
            self.current_suite[vehicle_id] = candidate
            return {"algorithm": candidate, "switched": False, "reason": "Initial approved suite"}

        if candidate == current:
            return {"algorithm": current, "switched": False, "reason": "Current suite remains optimal"}

        improvement = scores[candidate] - scores[current]
        if improvement > self.threshold:
            self.current_suite[vehicle_id] = candidate
            return {"algorithm": candidate, "switched": True, "reason": "Weighted score improvement exceeded threshold"}

        return {"algorithm": current, "switched": False, "reason": "Switch threshold not reached"}
