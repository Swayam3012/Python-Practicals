class Calculator:
    def add(self):
        a = 50
        b = 50
        result = self.calculate(a, b)
        print("Name: swayam balkate")
        print("Addition is:", result)

    def calculate(self, x, y):
        return x + y


obj = Calculator()
obj.add()
