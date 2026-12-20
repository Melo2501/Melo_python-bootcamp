# TODO: Rename the class, its attributes, and its methods so they say what they do
# TODO: Format the code the PEP 8 way: spaces, blank lines, one statement per line
# TODO: Add a class docstring and type hints to every method
# Keep the behavior: the last line must still print "Mouse: 23 left"


class Product:
    def __init__(self,name,quantity):
        """"""
        self.number=name
        self.quantity=quantity

    def add(self,x): self.quantity+=x

    def refactor(self,x):

        if x>self.quantity: raise ValueError("not enough")

        self.quantity-=x

    def display(self):
        return self.number+": "+str(self.quantity)+" left"

product=Product("Mouse",25)

product.add(3)

product.refactor(5)

print(product.define())
