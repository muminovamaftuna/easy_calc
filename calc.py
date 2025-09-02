class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Ошибка: деление на ноль!"
        return a / b

    def run(self):
        print("Выберите операцию: add, subtract, multiply, divide")
        operation = input("Введите операцию: ").strip().lower()
        a = float(input("Введите первое число: "))
        b = float(input("Введите второе число: "))

        if operation == "add":
            result = self.add(a, b)
        elif operation == "subtract":
            result = self.subtract(a, b)
        elif operation == "multiply":
            result = self.multiply(a, b)
        elif operation == "divide":
            result = self.divide(a, b)
        else:
            result = "Ошибка: неизвестная операция!"

        print("Результат:", result)

calc = Calculator()
calc.run()
