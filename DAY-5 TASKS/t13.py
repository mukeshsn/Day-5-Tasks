class Exam:
    def __init__(self,subject,max_marks):
        self.subject=subject
        self.max_marks=max_marks
class Practical(Exam):
    def evaluate(self,marks):
        print("Pass" if marks>=40 else "Fail")
