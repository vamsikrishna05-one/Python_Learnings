# Problem: Evaluate a postfix (Reverse Polish) arithmetic expression.
# Operators follow their two operands; a stack stores intermediate values.
# Enter tokens separated by spaces, for example: "5 2 - 3 *".
# Time: O(n) | Space: O(n)

def evaluate_postfix(expression):
    stack = []

    for tok in expression.split():
        if tok not in {"+", "-", "*", "/"}:
            stack.append(float(tok))
            continue

        if len(stack) < 2:
            raise ValueError("Invalid postfix expression: not enough operands")

        right = stack.pop()
        left = stack.pop()

        if tok == "+":
            stack.append(left + right)
        elif tok == "-":
            stack.append(left - right)
        elif tok == "*":
            stack.append(left * right)
        elif tok == "/":
            if right == 0:
                raise ZeroDivisionError("Division by zero")
            stack.append(left / right)

    if len(stack) != 1:
        raise ValueError("Invalid postfix expression")

    result = stack.pop()
    return int(result) if result.is_integer() else result


print(evaluate_postfix("5 2 - 3 *"))  # 9
print(evaluate_postfix("8 2 / 3 +"))  # 7.0
