class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery

    def charge(self, amount):
        """Charge the battery by a certain percentage."""
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        print(f"{self.model} charged to {self.battery}%.")

    def use(self, hours):
        """Simulate phone usage: battery drains based on time."""
        drain = hours * 10 
        self.battery -= drain
        if self.battery < 0:
            self.battery = 0
        print(f"{self.model} used for {hours} hour(s). Battery at {self.battery}%.")

    def info(self):
        """Display phone details."""
        return f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery}%"


class SmartphoneWithAI(Smartphone):
    def __init__(self, brand, model, storage, battery, ai_name):
        super().__init__(brand, model, storage, battery)
        self.ai_name = ai_name

    def use(self, hours):
        """AI-optimized usage drains less battery (polymorphism)."""
        drain = hours * 5  
        self.battery -= drain
        if self.battery < 0:
            self.battery = 0
        print(f"{self.model} (with {self.ai_name}) used for {hours} hour(s). Battery at {self.battery}%.")

    def ask_ai(self, question):
        """AI Assistant answers questions."""
        return f"{self.ai_name} says: That's a great question about '{question}'!"


phone1 = Smartphone("Samsung", "Galaxy S21", 128, 80)
phone2 = SmartphoneWithAI("Apple", "iPhone 15 Pro", 256, 90, "Siri")

print(phone1.info())
phone1.use(3)
phone1.charge(15)

print("\n" + phone2.info())
phone2.use(3)
print(phone2.ask_ai("How’s the weather today?"))