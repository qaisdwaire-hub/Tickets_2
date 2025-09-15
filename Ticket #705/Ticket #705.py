class Student:

    def __init__(self,name:str,student_id,grade:list[int]):
        self.name = name
        self.student_id = student_id
        self.grade = grade

    def gpa(self):
        return round(sum(self.grade)/len(self.grade),2)