"""Day 2: Check whether a string is a palindrome (ignore case and spaces)."""

def is_palindrome(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]

if __name__ == "__main__":
    print(is_palindrome("Madam"))            # True
    print(is_palindrome("Never odd or even"))  # True
    print(is_palindrome("Python"))           # False