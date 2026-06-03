acronymons = ["NASA", "FBI", "CIA", "UNESCO", "WHO"]

print("Acronyms First :" + str(acronymons)) 
acronymons.append("UNICEF")
acronymons.remove("FBI")
del acronymons[2]


print(acronymons[2])
print("Acronyms First :" + str(acronymons)) 

word = "NASA"

if word in acronymons:
    print(word + " is in the list of acronyms.")
else:
    print(word + " is not in the list of acronyms.")

for acronym in acronymons:    
    print(acronym)