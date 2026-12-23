class Student:
    def __init__(self, name, roll_no, age):
        self.name = name
        self.roll_no = roll_no
        self.age = age

    def display(self):
        print("Student Name:", self.name)

    def show_roll_no(self):
        print("Roll No:", self.roll_no)

    def show_age(self):
        print("Age:", self.age)


s1 = Student("Swayam Balkate", 131, 17)

s1.display()
s1.show_roll_no()
s1.show_age()
