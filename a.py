class student:
    rno = 10
    name = "Lohisree"
    grade = 7
    def intro(self):
        print("Hi this is", self.name,", Roll number = ", self.rno)
    def det(self):
        print("I study in grade", self.grade)
o1=student()
o1.intro()
o1.det()
o2=student()
o2.intro()
o2.det()
