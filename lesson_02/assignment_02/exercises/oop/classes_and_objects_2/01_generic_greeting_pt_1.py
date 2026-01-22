# Create a class named Cat for which calling Cat.generic_greeting prints Hello! I'm a cat!.

class Cat:
    def __init__(self):
        pass

    @classmethod
    def generic_greeting(cls):
        print("Hello! I'm a cat!")

Cat.generic_greeting()
# Expected output
# Hello! I'm a cat!