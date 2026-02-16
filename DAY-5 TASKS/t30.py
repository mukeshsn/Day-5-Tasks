class VehicleControl:
    def drive(self):
        pass
class EcoMode(VehicleControl):
    def drive(self):
        print("Driving in Eco Mode")
class SportMode(VehicleControl):
    def drive(self):
        print("Driving in Sport Mode")
SportMode().drive()
