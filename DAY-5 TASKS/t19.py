class Model:
    def train(self, data):
        self.data = data
    def predict(self, input_data):
        pass
class LinearModel(Model):
    def predict(self, input_data):
        return sum(input_data)
class TreeModel(Model):
    def predict(self, input_data):
        return max(input_data)
m = LinearModel()
m.train([1, 2, 3])
print(m.predict([4, 5]))
