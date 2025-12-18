class simple_calculator():
    def __init__(self,a,b,op):
        self.a = a
        self.b = b
        self.op = op


    def add(self,a,b):
        return a + b
    
    def substract(self,a,b):
        return a - b
    
    def multiply(self,a,b):
        return a * b
    
    def divide(self,a,b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Error! Division by zero."
    
    def operation(self,op):
        if op == '+':
            return self.add(self.a,self.b)
        elif op == '-':
            return self.substract(self.a,self.b)
        elif op == '*':
            return self.multiply(self.a,self.b)
        elif op == '/':
            return self.divide(self.a,self.b)
        else:
            return "Invalid operation"

def calculator_operations():
    while True:
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            operation = input("Enter operation (+, -, *, /): ")
            calc = simple_calculator(num1, num2, operation)
            result = calc.operation(operation)
            print(f"The result is: {result}")
        except ValueError:
            print("Invalid input! Please enter numeric values.")
        if input("Do you want to perform another calculation? (yes/no): ").lower() != 'yes':
            break

calculator_operations()
