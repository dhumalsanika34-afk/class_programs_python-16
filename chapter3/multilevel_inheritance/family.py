class Grandfather:
    surname="Dhumal"
    name = "Gajanan"
    def display(self):
        print("Grandfather's name is:", self.name)
        print("Grandfather's surname is:", self.surname)
class Father(Grandfather):
    name1= "Nandkumar"
    def display2(self):
        print("Father's name is:", self.name1)
        print("Father's surname is:", self.surname)
        
class son(Father):
    name2= "Rohit"
    def display3(self):
        print("Son's name is:", self.name2)
        print("Son's surname is:", self.surname)
s=son()
s.display()
s.display2()
s.display3()