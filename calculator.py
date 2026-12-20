class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b


if __name__ == "__main__":

    calc = Calculator()

    print("Python Calculator Application")

    print("Addition:", calc.add(10, 20))

    print("Subtraction:", calc.subtract(40, 20))

    print("Multiplication:", calc.multiply(5, 4))
