def check_positive_function(num):

    assert num is not None, "Number should not be None"
    assert num != 0, "Number should not be zero"

    if num > 0:
        print("The number is positive")
    else:
        print("The number is negative")


# Function calls
check_positive_function(10)
check_positive_function(-5)
check_positive_function(0)
