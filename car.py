

class Car:
    # this is a constructor 
    # it is also called dunder method, dunder means double underscore
    def __init__(self,model,year,color,for_sale):
        self.model = model
        self.year = year
        self.color = color
        self.for_sale = for_sale

    def drive(self):
        print(f"Drive {self.model}")

    def stop(self):
        print("Stop.....!")