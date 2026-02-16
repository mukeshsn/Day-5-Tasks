class Employee:
    def __init__(self,name,desig,salary):
        self.name=name
        self.desig=desig
        self.salary=salary
    def final_salary(self):
        if self.desig=="Manager":
            print(self.salary+5000)
        elif self.desig=="Staff":
            print(self.salary+2000)
        else:
            print(self.salary)
e=Employee("Arun","Manager",30000)
e.final_salary()
