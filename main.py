class Dog:
    species = "Canis familiaris"  # Class variable

    def __init__(self, breed, name):
        self.breed = breed          # Instance variable
        self.name = name            # Instance variable

    def display(self):
        print(f"Name: {self.name}")
        print(f"Breed: {self.breed}")
        print(f"Species: {Dog.species}")
        print()

dog1 = Dog("Labrador Retriever", "Buddy")
dog2 = Dog("German Shepherd", "Max")

dog1.display()
dog2.display()