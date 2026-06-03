
### A dictionary can contain a list as a value, and you can access the items in that list.
#students is a key in the contacts dictionary, and its value is a list of dictionaries, each representing a student with their name and email. The for loop iterates through each student in the 'students' list and prints their email address.
dist contacts = {
'number': '3',
'students': [
    {'name': 'John','email': 'john@example.com'},
    {'name': 'Jane','email': 'jane@example.com'},
    {'name': 'Doe','email': 'doe@example.com'}
]
}

for student in contacts['students']:
    print (student['email'])
