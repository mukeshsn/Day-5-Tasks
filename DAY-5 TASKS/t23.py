class Attendance:
    def __init__(self, student):
        self.student = student
    def mark(self):
        pass
class ManualAttendance(Attendance):
    def mark(self):
        print(self.student, "marked present manually")
class BiometricAttendance(Attendance):
    def mark(self):
        print(self.student, "marked present via biometric")
BiometricAttendance("Mukesh").mark()
