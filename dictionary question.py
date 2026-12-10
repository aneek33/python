students_dict = {
    "Ram": "Cricket",
    "Naresh": "Football",
    "Vani": "Tennis",
    "Rahim": "Cricket",
    "Deepak": "Boxing"
}
user_input = input().split()
key = user_input[0]
value = user_input[1]
students_dict[key] = value
print(students_dict)