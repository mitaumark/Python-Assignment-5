class Vehicle:
    def move(self):
        pass   # This will be overridden by subclasses


# Subclasses with their own implementation of move()
class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road!")


class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky!")


class Boat(Vehicle):
    def move(self):
        print("🚤 Sailing on the water!")


class Bike(Vehicle):
    def move(self):
        print("🚴‍♂️ Pedaling along the path!")