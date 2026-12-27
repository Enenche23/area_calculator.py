class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def set_width(self, width):
        self.width = width
    
    def set_height(self, height):
        self.height = height
    
    def get_area(self):
        return self.width * self.height
    
    def get_perimeter(self):
        return 2 * (self.width + self.height)
    
    def get_diagonal(self):
        return (self.width ** 2 + self.height ** 2)**0.5
    
    def get_picture(self):
        if self.width > 50 or self.height > 50:
            return "Too big for picture."
        return ("*" * self.width + "\n") * self.height
    
    def get_amount_inside(self, shape):
        return (self.width // shape.width) * (self.height // shape.height)

    def __str__(self):
        return f'Rectangle(width={self.width}, height={self.height})'

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

    def set_width(self, side):
        self.set_side(side)

    def set_height(self, side):
        self.set_side(side)

    def set_side(self, side):
        self.width = side
        self.height = side

    def __str__(self):
        return f'Square(side={self.width})'

rectangle_area = Rectangle(3, 6).get_area()
print(rectangle_area)

square_area = Square(5).get_area()
print(square_area)

rectangle_perimeter = Rectangle(3, 6).get_perimeter()
print(rectangle_perimeter)

square_perimeter = Square(5).get_perimeter()
print(square_perimeter)

rectangle_diagonal = Rectangle(3, 6).get_diagonal()
print(rectangle_diagonal)

square_diagonal = Square(5).get_diagonal()
print(square_diagonal)

new_rectangle_str = Rectangle(15, 30)
print(new_rectangle_str)

new_square_str = Square(10)
print(new_square_str)

another_square_str = Square(4)
another_square_str.set_width(8)
another_square_str.set_height(12)
print(another_square_str)

rectangle_get_amount_square = Rectangle(15, 10).get_amount_inside(Square(5))
print(rectangle_get_amount_square)

rectangle_get_amount_rectangle = Rectangle(4,8).get_amount_inside(Rectangle(3, 6))
print(rectangle_get_amount_rectangle)

rectangle_get_amount_rectangle2 = Rectangle(2, 3).get_amount_inside(Rectangle(3, 6))
print(rectangle_get_amount_rectangle2)
