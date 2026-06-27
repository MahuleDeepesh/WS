my_dictionary ={'name': 'John', 'age':30, 'city':'New York'}
print(my_dictionary)

for key, value in my_dictionary.items():
    print(f"{key}: {value}")


for key in my_dictionary.keys():
    if key == 'age':
        print(f"John's age is: {my_dictionary[key]}")

