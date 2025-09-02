class Vehicle:
    def move(self):
        """Default move method - to be overridden by child classes."""
        print("This vehicle moves in some way.")


class Car(Vehicle):
    def move(self):
        print("🚗 The car is driving on the road.")


class Plane(Vehicle):
    def move(self):
        print("✈️ The plane is flying in the sky.")


class Boat(Vehicle):
    def move(self):
        print("🚤 The boat is sailing on the water.")


class Bicycle(Vehicle):
    def move(self):
        print("🚴 The bicycle is pedaling forward.")

vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    v.move()
