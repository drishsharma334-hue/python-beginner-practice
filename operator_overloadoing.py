class complex:
    def __init__(self,real,imag):
        self.real = real
        self.imag = imag
    def __add__(self,other):
     r = self.real + other.real
     i = self.real + self.imag
     return complex(r,i)
    def display(self):
        print(f"{self.real} + {self.imag}i") 
c1 = complex(3,4)
c2 = complex(5,6)

print("first complex number:")
c1.display()

print("secound complex number:")
c2.display()

c3 = c1 + c2

print("sum:")
c3.display()
    
