"""Remove adjacent equal characters using a stack."""


def remove_dups(text):
    stack = []
    for character in text:
        if stack and character == stack[-1]:
            stack.pop()
        else:
            stack.append(character)
    return "".join(stack)


if __name__ == "__main__":
    print(remove_dups("abbaca"))
