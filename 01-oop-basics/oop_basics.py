from copy import copy, deepcopy

# Parent Class
class ParentClass:
    # Class variable
    category = "Generic Parent"

    def __init__(self, name, value):
        # Instance variables
        self.name = name
        self.value = value

    def describe(self):
        return f"Parent Object -> Name: {self.name}, Value: {self.value}, Category: {ParentClass.category}"


# Child Class (Inheritance)
class ChildClass(ParentClass):
    # New class variable
    child_type = "Extended Child"

    def __init__(self, name, value, extra, items):
        super().__init__(name, value)
        # New instance variables
        self.extra = extra
        self.items = items  # nested mutable list

    # New method
    def add_item(self, item):
        self.items.append(item)

    # Override parent method
    def describe(self):
        return (f"Child Object -> Name: {self.name}, Value: {self.value}, Extra: {self.extra}, "
                f"Items: {self.items}, Category: {ParentClass.category}, ChildType: {ChildClass.child_type}")


# Namespace Demonstration
def demonstrate_namespaces():
    print("\n=== Namespace Demonstration ===")

    obj1 = ChildClass("Obj1", 10, "Extra1", ["A"])
    obj2 = ChildClass("Obj2", 20, "Extra2", ["B"])

    # Access class variable through class
    print("Class variable via class:", ChildClass.child_type)

    # Access class variable through object
    print("Class variable via object:", obj1.child_type)

    # Add new attribute to only one object
    obj1.new_attribute = "UniqueToObj1"

    print("\nObject 1 namespace:", obj1.__dict__)
    print("Object 2 namespace:", obj2.__dict__)

    print("\nClass namespace:", ChildClass.__dict__)


# Shallow vs Deep Copy Demonstration
def demonstrate_copying():
    print("\n=== Copy Demonstration ===")

    original = ChildClass("CopyTest", 99, "ExtraCopy", ["X", ["Nested"]])

    shallow = copy(original)
    deep = deepcopy(original)

    # Modify nested data
    original.items[1].append("Changed")

    print("\nOriginal:", original.describe())
    print("Shallow Copy:", shallow.describe())
    print("Deep Copy:", deep.describe())

    print("\nExplanation:")
    print("- Shallow copy shares nested mutable objects with the original.")
    print("- Deep copy creates a fully independent copy, including nested objects.")


# Main Function
def main():
    print("=== Unit 1 OOP Assignment ===")

    # Parent object
    parent = ParentClass("BaseParent", 123)
    print("\nParent describe():")
    print(parent.describe())

    # Child object
    child = ChildClass("ChildOne", 50, "ExtraChild", ["Start"])
    child.add_item("AddedItem")
    print("\nChild describe():")
    print(child.describe())

    demonstrate_namespaces()
    demonstrate_copying()


if __name__ == "__main__":
    main()
