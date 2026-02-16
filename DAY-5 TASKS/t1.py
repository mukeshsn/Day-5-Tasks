class Student:
    def __init__(self,name,dept,cgpa,year):
        self.name=name
        self.dept=dept
        self.cgpa=cgpa
        self.year=year
    def check_eligibility(self):
        if self.cgpa>=7 and self.year>=3:
            print("Eligible")
        else:
            print("Not Eligible")
s=Student("Mukesh","CSE",8.2,4)
s.check_eligibility()
