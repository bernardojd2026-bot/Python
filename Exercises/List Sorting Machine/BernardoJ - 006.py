"""LIST SORTING MACHINE"""

def is_sorted(lst):
    
    for i in range(len(lst) - 1):  
        if lst[i] > lst[i + 1]:  
            return False
    return True  

# Main Program
def main():
    test_lists = [
        [],  # Empty list (should return True)
        [1],  # Single element (should return True)
        [1, 2, 3, 4, 5],  # Sorted list (should return True)
        [5, 4, 3, 2, 1],  # Descending order (should return False)
        [1, 3, 2, 4, 5],  # Unsorted list (should return False)
        [1, 2, 2, 3, 4],  # Sorted list with duplicates (should return True)
    ]
    
    for lst in test_lists:
        print(f"List: {lst} -> Is sorted? {is_sorted(lst)}")

# Run the main function
if __name__ == "__main__":
    main()
