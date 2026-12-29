class Student:
    def __init__(self, name):
        self._name = name

    def show(self):
        print("Student Name:", self._name)

class Teacher:
    def show(self):
        print("Teacher is teaching")

s = Student("Modina Akter")
t = Teacher()
s.show()
t.show()
