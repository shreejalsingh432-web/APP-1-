def check_keys(data):
    first_keys = set(data[0].keys())

    for d in data:
        assert set(d.keys()) == first_keys, \
            "All dictionaries must have the same key names"

    print("All dictionaries have consistent key names.")


# Function call
students = [
    {"name": "Shreejal", "age": 10, "course": "BTech"},
    {"name": "Rahul", "age": 11, "course": "BTech"},
    {"name": "Priya", "age": 9, "course": "BTech"}
]

check_keys(students)
