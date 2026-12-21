"""
Original problem: https://prachub.com/interview-questions/convert-a-postfix-expression-to-infix-with-the-fewest-parentheses
The edge cases are quite tricky to catch.
"""

def postfix_to_infix(expression: str) -> str:
    stack = []
    for char in expression:
        if char in "+-*/":
            right_operation, right_operand = stack.pop()
            left_operation, left_operand = stack.pop()
            if char in "*/" and right_operation in "+-":
                right_operand = "(" + right_operand + ")"
            if char in "*/" and left_operation in "+-":
                left_operand = "(" + left_operand + ")"

            # Mistake: Missed this edge case out
            if char in "-" and right_operation in "+-":
                right_operand = "(" + right_operand + ")"
            # Mistake: Missed this edge case out
            if char in "/" and right_operation in "*/":
                right_operand = "(" + right_operand + ")"
            
            stack.append([char, left_operand + char + right_operand])

        else:
            stack.append(["|", char])

    return stack[-1][1]
