import string

def is_shifted_string(orig: str, final: str) -> bool:
    # 1. Lengths must be equal
    if len(orig) != len(final):
        return False
        
    # 2. Limitation 1: String must be between 1 and 100 characters
    if not (1 <= len(orig) <= 100):
        return False
        
    # 3. Limitation 2: String must be lowercase
    if not all(char in string.ascii_lowercase for char in orig + final):
        return False

    # 4. Logic
    # Concatenating the original string with itself creates a sequence that contains every possible shift of said string
    concatenated = orig + orig
    return final in concatenated

# Protect test execution 
if __name__ == "__main__":
    # Test Cases
    print("---")
    print(is_shifted_string("details", "tailsde")) # Example A: Should be True
    print(is_shifted_string("limits", "litims"))   # Example B: Should be False
    print("---")
    print(is_shifted_string("test", "test"))       # True (0 shift)
    print(is_shifted_string("test", "stte"))       # True (2 shift)
    print(is_shifted_string("test", "tes1"))       # False (Fails Limitation 2)
    print(is_shifted_string("test", ""))           # False (Fails Limitation 1)
    print(is_shifted_string("test", "testt"))      # False (Fails length check)
    print(is_shifted_string("test", "tets"))       # False (No shift exists)
