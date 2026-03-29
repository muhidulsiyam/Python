class point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def display(self):
        print(self.x,self.y)

        def up(self):
            self.y += 1

            def distance(self, p2):
                return ((self.x - p2.x)**2 + (self.y - p2.y)**2)**0.5

p1 = point (2,2)
p2 = point (3,3)

p1.display()
p2.display()    
p1.up(p2)