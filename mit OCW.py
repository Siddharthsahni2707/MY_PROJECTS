##################################### ROBOT CHEERLEADER ######################################


an_letters = "aefghisdfweklonDEWTIDWPMNXZGQ"
word = input("enter the I WILL CHEER FOR YOU: ")
times = int(input("enter the enthusiasm level between(1-10): "))

i = 0 
while i < len(word):
    char = word[i]
    if char in an_letters:
        print(f"GIVE ME A {char}!")
    else:
        print(f"GIVE ME AN {char}!")
    i+=1
print("WHAT DOES THAT SPELLLL?")

for i in range(times):
    print(word,"!!")
    

