from App import add_numbers, greet


def test_add_numbers():
    assert add_numbers(2, 3) == 5, "Expected 2 + 3 to equal 5"
    assert add_numbers(-1, 1) == 0, "Expected -1 + 1 to equal 0"
    print("PASS: test_add_numbers")


def test_greet():
    result = greet("DevOps")
    assert "DevOps" in result, "Expected name inside greeting"
    print("PASS: test_greet")


if __name__ == "__main__":
    test_add_numbers()
    test_greet()
    print("All unit tests passed successfully!")