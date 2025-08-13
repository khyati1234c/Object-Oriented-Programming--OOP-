class Bird:
    def __init__(self,colour,age):
        self.age=age
        self.colour=colour
    def display(self):
        print("colour is ",self.colour)
        print("age is ",self.age)
b1=Bird("gray",5)
b1.display()
print()
b2=Bird("dark green",6)
b2.display()