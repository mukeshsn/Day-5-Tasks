class Device:
    def __init__(self,id):
        self.id=id
        self.status="OFF"
    def turn_on(self):
        self.status="ON"
        print("Device ON")
    def turn_off(self):
        self.status="OFF"
        print("Device OFF")
