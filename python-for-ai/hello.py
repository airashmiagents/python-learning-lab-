def my_calculator(a, b, operation):
    """Use the a, b, operation passed in — don't overwrite with input()."""
    if operation == "+":
        result = a + b
    elif operation == "-":
        result = a - b
    elif operation == "*":
        result = a * b
    elif operation == "/":
        if b == 0:
            print("Cannot divide by zero")
            return None
        result = a / b
    else:
        print("Invalid operation")
        return None
    print(result)
    return result


result = my_calculator(10, 20, "+")
print(result)  # 30
