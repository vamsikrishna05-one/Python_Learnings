"""Check whether a string reads the same forwards and backwards."""


def is_palindrome(text):
    left = 0
    right = len(text) - 1

    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1

    return True


if __name__ == "__main__":
    print(is_palindrome("racecar"))
    print(is_palindrome("hello"))
