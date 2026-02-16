class Patient:
    def __init__(self, pid, name, diagnosis):
        self.pid = pid
        self.name = name
        self.diagnosis = diagnosis
    def treatment_cost(self):
        pass
class GeneralPatient(Patient):
    def treatment_cost(self):
        return 2000
class CriticalPatient(Patient):
    def treatment_cost(self):
        return 10000
p = CriticalPatient(1, "Rahul", "Surgery")
print(p.treatment_cost())
