age = int(input("how old are you? \n"))
decades = age// 10
print("you are " + str(decades) + " decades old")

if decades >= 10:
    print("you are old")
elif decades >= 5:
    print("you are middle aged")
else:    print("you are young")