#Activity One
#base class for the smartphone
class Smartphone:
    def __init__(self, brand, model, storage, ram, origin):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.ram = ram          # in GB
        self.origin = origin    # Country of origin

    def get_specs(self):
        return f"The New {self.brand} {self.model} of {self.storage}GB Storage and {self.ram}GB RAM originating from {self.origin}"
    
#Inheritance subclass for Android smartphones
class AndroidSmartphone(Smartphone):    # Inherits properties from Smartphone
    def __init__(self, brand, model, storage, ram, origin, android_version):    # New attribute specific to Android version smartphones
        super().__init__(brand, model, storage, ram, origin)    # Call the constructor of the base class
        self.android_version = android_version  # New attribute for Android version

    def get_specs(self):    # Override the method to include Android version
        base_specs = super().get_specs()    # Call the method from the base class
        return f"{base_specs} runs on Android {self.android_version}"   # Append Android version info
    
    def is_android(self):    # New method specific to Android smartphones
        return True         # Return True if it's an Android smartphone
    
#Inheritance subclass for iOS smartphones
class iOSSmartphone(Smartphone):    # Inherits properties from Smartphone
    def __init__(self, brand, model, storage, ram, origin, ios_version):    # New attribute specific to iOS version smartphones
        super().__init__(brand, model, storage, ram, origin)    # Call the constructor of the base class
        self.ios_version = ios_version  # New attribute for iOS version

    def get_specs(self):    # Override the method to include iOS version
        base_specs = super().get_specs()    # Call the method from the base class
        return f"{base_specs} runs on iOS {self.ios_version}"   # Append iOS version info
    
    def is_ios(self):    # New method specific to iOS smartphones
        return True         # Return True if it's an iOS smartphone

# Example usage:
if __name__ == "__main__":   # This is the main entry point of the program
    android_phone = AndroidSmartphone("Samsung", "Galaxy S21", 128, 8, "South Korea", "11")     # Create an instance of AndroidSmartphone
    ios_phone = iOSSmartphone("Apple", "iPhone 13", 256, 6, "USA", "15")   # Create an instance of iOSSmartphone

    print(android_phone.get_specs())
    print(ios_phone.get_specs())

    print(f"The Android phone an Android device? {android_phone.is_android()}")
    print(f"The iOS phone an iOS device? {ios_phone.is_ios()}")

#Activity Two
#Polymorphism - Demonstration of polymorphism with different transportation modes
class transportation:   # Base class for transportation
    def travel(self):
        return "Traveling by land"

# Subclasses for different modes of transportation
class Airplane(transportation):
    def travel(self):
        return "Flying in the sky"

class Ship(transportation):
    def travel(self):
        return "Sailing on the water"
    
class Car(transportation):
    def travel(self):
        return "Driving on the road"
    
class Bicycle(transportation):
    def travel(self):
        return "Cycling on the path"
    
# Function to demonstrate polymorphism
def start_journey(vehicle):  # Function that takes a transportation object
    print(vehicle.travel())  # Calls the travel method of the passed object
     

# Example usage:
if __name__ == "__main__":
    vehicles = [Airplane(), Ship(), Car(), Bicycle()]  # List of different transportation objects

    for vehicle in vehicles:  # Iterate through each vehicle
        start_journey(vehicle)  # Start journey with the current vehicle
        print()  