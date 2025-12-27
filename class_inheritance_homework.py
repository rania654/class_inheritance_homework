class cars():
    __size = "large"
    def __init__(self,speed,colour):
        self.speed = speed
        self.colour = colour

    def getta_function(self,speed):
        self.speed = speed
        return self.speed
    
    def setta_function(self):
        self.__size = "medium"
        print(self.__size)
    
    def display_all(self):
        print(self.getta_function("500mph"))
        self.setta_function()
        print(self.colour)

class car_type(cars):
    def __init__(self,speed,colour,category,model):
        cars.__init__(self,speed,colour)
        self.category = category
        self.model = model

    def display_all(self):
        print(self.getta_function("500mph"))
        self.setta_function()
        print(self.colour)
        print(self.category)
        print(self.model)

rolls_royce = car_type("500mph","black","A","AA")
rolls_royce.display_all()
