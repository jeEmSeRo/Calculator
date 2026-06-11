class Calculator():
    def __init__(self,num1, num2):
        self.num1 = num1
        self.num2 = num2

    def get_addition(self):
        return self.num1 + self.num2

    def get_substraction(self):
        return self.num1 - self.num2

    def get_divition(self):
        return self.num1 / self.num2
    
    def get_multiply(self):
        return self.num1 * self.num2
    
        
    
while True:
    print("--MENU--")
    print("1.- ADD")
    print("2.- SUBDSTRACT")
    print("3.- Multiply")
    print("4.-DIVIDE")
    print("5.- EXIT")
    decision = int(input("What would you like to do: "))
    if decision == 5:
        print("Good Bye")
        break
    num1 = float(input("Whats the first number: "))
    num2 = float(input("Whats the second: "))
    a1 = Calculator(num1 , num2)
    if decision == 1:
        a1.get_addition()
    elif decision == 2:
        a1.get_substraction()
    elif decision == 3:
        a1.get_multiply()
    elif decision == 4:
        a1.get_divition()
    else:
        print("Picked somethin else")
        continue

    