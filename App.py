def add_numbers(a, b):
    """Returns the sum of two numbers."""
    return a + b


def greet(name):
    """Returns a friendly greeting."""
    return f"Hello, {name}! Welcome to AWS DevOps CI."


if __name__ == "__main__":
    print(greet("Student"))
    print("2 + 3 =", add_numbers(2, 3))