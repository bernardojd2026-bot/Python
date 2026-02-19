class Student:
    def __init__(self, name):
        self.name = name

    # Method to compare equality
    def __eq__(self, other):
        if isinstance(other, Student):
            return self.name == other.name
        return False

    # Method to compare less than
    def __lt__(self, other):
        if isinstance(other, Student):
            return self.name < other.name
        return False

    # Method to compare greater than or equal to
    def __ge__(self, other):
        if isinstance(other, Student):
            return self.name >= other.name
        return False

# Main function to test the comparison operators
def main():
    student1 = Student("Alice")
    student2 = Student("Bob")
    student3 = Student("Alice")
    
    # Test equality
    print(f"Is {student1.name} equal to {student2.name}? {student1 == student2}")
    print(f"Is {student1.name} equal to {student3.name}? {student1 == student3}")
    
    # Test less than
    print(f"Is {student1.name} less than {student2.name}? {student1 < student2}")
    print(f"Is {student2.name} less than {student1.name}? {student2 < student1}")
    
    # Test greater than or equal to
    print(f"Is {student1.name} greater than or equal to {student2.name}? {student1 >= student2}")
    print(f"Is {student2.name} greater than or equal to {student1.name}? {student2 >= student1}")
    print(f"Is {student1.name} greater than or equal to {student3.name}? {student1 >= student3}")

# Call the main function
if __name__ == "__main__":
    main()
