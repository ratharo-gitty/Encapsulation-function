import turtle 

#Encapsulation is the concept of bundling data/properties and function together within a class.

#It involves creating a class to encapsulate the turtle objects and it's associated attributes and behaviors.




#1. Create a Class 
class ShapeObj:
    #1.1. Create obj constructor (Data, Props)
    def __init__(self, color):
        self.tur = turtle.Turtle()
        self.tur.color(color)
    #1.2. Create functionality for the obj
    def draw_square(self, size):
        for _ in range(4):
            self.tur.forward(size)
            self.tur.right(90)
#2. Create obj from Class created in.1 
my_turtle = ShapeObj("blue")
#3. Accessing object's function
my_turtle.draw_square(100)


turtle.done()