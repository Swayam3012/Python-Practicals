class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        print("Constructor called")

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)


s1 = Student("Swayam",131)
s1.display()
