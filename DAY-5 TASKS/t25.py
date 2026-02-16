class InferenceEngine:
    def execute(self, data):
        pass
class RuleBasedEngine(InferenceEngine):
    def execute(self, data):
        return "Rule-based result"
class NeuralEngine(InferenceEngine):
    def execute(self, data):
        return "Neural network result"
e = NeuralEngine()
print(e.execute([1, 2, 3]))
