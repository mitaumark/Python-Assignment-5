class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage   
        self.battery = battery 
    
    def call(self, contact):
        return f"{self.brand} {self.model} is calling {contact}..."
    
    def charge(self, amount):
        self.battery += amount
        return f"{self.brand} {self.model} charged. Battery: {self.battery}mAh"
    
    def __str__(self):
        return f"{self.brand} {self.model} ({self.storage}GB, {self.battery}mAh)"


# Child Class: GamingPhone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        # Call parent constructor
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system  
    
    # Polymorphism: overriding method
    def call(self, contact):
        return f"{self.brand} {self.model} (Gaming Edition) is voice-chatting with {contact} 🎮"
    
    def play_game(self, game):
        return f"Playing {game} on {self.brand} {self.model} with {self.cooling_system} cooling!"
