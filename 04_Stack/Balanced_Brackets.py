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


print(balanced_brackets("([]){}"))
print(balanced_brackets("([)]"))
print(balanced_brackets("((("))
print(balanced_brackets(""))
