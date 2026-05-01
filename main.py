5-m
class Shape:
    def __init__(self, name, color):
        self.name = name
        self.color = color
        
    def area(self):
        print("Shakl Yuzasi aniqlanmagan")
        
    
class Rectangle(Shape):
    def __init__(self, name, color, width, height):
        super().__init__(name, color)
        self.width = width
        self.height = height
        
    def area(self):
        print("Yuzani hisoblaydi")
        
s1 = Rectangle("Ali", "Qora", 99, 55)
s1.area()
