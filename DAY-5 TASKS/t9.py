class Student:
    def __init__(self,name):
        self.name=name
        self.courses=[]
    def register(self,course):
        if course not in self.courses:
            self.courses.append(course)
        else:
            print("Already Registered")
s=Student("Mukesh")
s.register("Python")
