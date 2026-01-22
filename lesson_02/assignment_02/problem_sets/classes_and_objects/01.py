# Given the following code, create the Person class needed to make the code work as shown:

'''
PEDAC
P:
- Person class should create obj w/ name
E:
- Passing 'bob' to Person assigns it to self.name
- bob.name reassigns the name, so it's a setter property

D:
- N/A
A:
- Create Person class
- Make object's name what's passed to Person ('bob')
- Reassign object's name to 'Robert'

C:
'''
class Person:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, name):
        self._name = name


bob = Person('bob')
print(bob.name)           # bob
bob.name = 'Robert'
print(bob.name)           # Robert