class vehicle:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
    def display_vehicle(self):
        print("brand:",self.brand)
        print("model:",self.model)

class car(vehicle):
    def __init__(self,brand,model,fueltype,no_of_seats):
        super().__init__(brand,model)
        self.fueltype = fueltype
        self.no_of_seats = no_of_seats
    def display_car(self):
        print("fueltype:",self.fueltype)
        print("no_of_seats:",self.no_of_seats)

c = car("toyota","fortuner","diesel",7)
c.display_vehicle()
c.display_car()
 
    
            
