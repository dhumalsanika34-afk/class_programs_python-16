class values():
    num1=int(input("enter the frist number for oprations:"))
    num2=int(input("enter the second number for opration:"))
    
class operation(values):
    def add(self):
        print("Addition:", self.num1+self.num2)
    
    def sub(self):
            print("substraction:", self.num1-self.num2)
    
    def mult(self):
            print("multiplication:", self.num1*self.num2)
            
    def div(self):
            print("Division:", self.num1/self.num2)
            
a=operation()
a.add()
a.sub()
a.mult()
a.div()
