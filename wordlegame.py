wordunup = input("Set the word for someone to guess: ")
word = wordunup.upper()
count = 0
confirm = False
display = ""
while(confirm == False):
    user1 = input(f"What is your guess, the word has {len(word)} letters: ")
    user = user1.upper()
    if user == word:
        confirm = True
    elif len(user) != len(word):
        print("Please input a word that matches the word count.")
    elif len(user) == len(word):
        count = 0
        display = ""
        while(count < len(word)):
            if user[count] == word[count]:
                #print(f"{user[count]} matches")
                display += user[count]
                count += 1
            else: 
                #print(f"{user[count]} does not match")
                display += "-"
                count += 1
        print(f"Display: {display}") 
print(f"Nice! the word was {word}")