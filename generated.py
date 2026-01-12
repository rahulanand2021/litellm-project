
import unittest

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
            
    return -1

class TestBinarySearch(unittest.TestCase):

    def test_basic_functionality(self):
        self.assertEqual(binary_search([1, 2, 3, 4, 5], 3), 2)  # Target in the middle
        self.assertEqual(binary_search([1, 2, 3, 4, 5], 1), 0)  # Target at the beginning
        self.assertEqual(binary_search([1, 2, 3, 4, 5], 5), 4)  # Target at the end
        self.assertEqual(binary_search([1, 2, 3, 4, 5], 6), -1)  # Target not in the array

    def test_edge_cases(self):
        self.assertEqual(binary_search([], 1), -1)          # Empty array
        self.assertEqual(binary_search([1], 1), 0)           # Single element, target found
        self.assertEqual(binary_search([1], 2), -1)          # Single element, target not found
        self.assertEqual(binary_search([1, 2], 2), 1)        # Two elements, target found at end
        self.assertEqual(binary_search([1, 2], 3), -1)       # Two elements, target not found

    def test_error_cases(self):
        with self.assertRaises(TypeError):
            binary_search(None, 1)                          # None as input
        with self.assertRaises(TypeError):
            binary_search([1, 2, 3], None)                  # None as target
        with self.assertRaises(TypeError):
            binary_search([1, 2, 3], "string")               # Non-integer target
        with self.assertRaises(TypeError):
            binary_search("not a list", 1)                   # Invalid array type

    def test_various_input_scenarios(self):
        self.assertEqual(binary_search([10, 20, 30, 40, 50], 10), 0)  # Target at beginning
        self.assertEqual(binary_search([10, 20, 30, 40, 50], 50), 4)  # Target at end
        self.assertEqual(binary_search([10, 20, 30, 40, 50], 25), -1) # Target not found
        self.assertEqual(binary_search([1, 3, 5, 7, 9, 11, 13, 15], 15), 7)  # Target at the end
        self.assertEqual(binary_search([10, 20], 10), 0) # Small list, target found at beginning
        self.assertEqual(binary_search([10, 20], 30), -1) # Small list, target not found

if __name__ == "__main__":
    unittest.main()
