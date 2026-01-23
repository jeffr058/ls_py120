# What is the method resolution order and why is it important?

'''
The MRO is the order Python searches the classes for a method. It starts in the class the method is invoked in, and if the method isn't found there, it searches all superclasses from left to right, going up the inheritance chain for each class, until it finds the first occurrence of the method. If it doesn't find the method at all, it raises an error.

It is important to know the MRO because knowing how the search is conducted will result in expected results (in the event multiple methods share the same name in the inheritance chain).
'''