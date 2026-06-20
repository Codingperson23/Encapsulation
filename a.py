class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return str(self.x) + ", " + str(self.y)
    

p1 = Point(2,3)
print(p1)
p1 = Point()
print(p1)