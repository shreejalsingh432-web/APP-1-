def check_dictionary(d):
    assert "name" in d and d["name"] == "Shreejal", \
        "Dictionary must contain the key-value pair name: Shreejal"

    print("Dictionary:", d)
    print("Name:", d["name"])

student = {"name": "Shreejal", "age": 12, "course": "BTech"}

check_dictionary(student)
