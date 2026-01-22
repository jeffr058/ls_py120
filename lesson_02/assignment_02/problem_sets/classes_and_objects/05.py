class Person:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return f'{self.first_name} {self.last_name}'.strip()

    @name.setter
    def name(self, name):
        parts = name.split()
        self.first_name = parts[0]
        if len(parts) > 1:
            self.last_name = parts[1]
        else:
            self.last_name = ''

    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, first_name):
        self._first_name = first_name

    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, last_name):
        self._last_name = last_name

    def __str__(self):
        return self.name

bob = Person('Robert Smith')
print(f"The person's name is: {bob}")
# I think it prints the info about the object 

bob = Person('Robert Smith')
print(f"The person's name is: {bob}")
# I think it prints "The person's name is: Robert Smith" because the
# string interpolation in the f-string calls `__str__` from `bob`, which
# returns the name as string