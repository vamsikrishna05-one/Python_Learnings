# Problem: Check whether brackets are correctly matched and nested.
# Stack: the most recently opened bracket must close first.
# Time: O(n) | Space: O(n)

def balanced_brackets(expression):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in expression:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()

    return len(stack) == 0


print(balanced_brackets("([]){}"))  # True
print(balanced_brackets("([)]"))    # False
print(balanced_brackets("((("))     # False
print(balanced_brackets(""))        # True
