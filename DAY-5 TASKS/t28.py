class Sensor:
    def read(self, value):
        pass
class TemperatureSensor(Sensor):
    def read(self, value):
        return value, "°C"
class PressureSensor(Sensor):
    def read(self, value):
        return value, "Pa"
t = TemperatureSensor()
print(t.read(35))
