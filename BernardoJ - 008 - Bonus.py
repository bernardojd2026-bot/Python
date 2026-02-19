import random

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

    # String representation to easily print student information
    def __repr__(self):
        return f"Student(name: {self.name})"


# Main function to test the comparison operators
def main():
    # Create a list of Student objects
    students = [
        Student("Alice"),
        Student("Bob"),
        Student("Charlie"),
        Student("Diana"),
        Student("Eve"),
    ]
    
    # Display students before shuffling
    print("Before shuffling:")
    print(students)
    
    # Shuffle the list
    random.shuffle(students)
    
    # Display students after shuffling
    print("\nAfter shuffling:")
    print(students)
    
    # Sort the list of students
    students.sort()
    
    # Display students after sorting
    print("\nAfter sorting:")
    print(students)


# Call the main function
if __name__ == "__main__":
    main()
