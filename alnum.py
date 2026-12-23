def check_string(s):
    assert s.isalnum(), "String must contain only alphanumeric characters"

    print("Valid string:", s)


# Function calls
check_string("Python123")
check_string("Hello@123")
