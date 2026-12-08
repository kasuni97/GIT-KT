'''
Rock Paper Scissors
Rules - Rock win against Scissors
        Scissors win against Paper
        Paper wins against Rock
'''
import random
Rock = "0"
Paper = "1"
Scissors = "2"
User_Choice =input("Enter your choice [Rock = 0, Paper = 1, Scissors = 2] : ")
Computer_Choice = random.choice(["0","1","2"])
print("Computer_Choice : ",Computer_Choice)
if (User_Choice == "0" and Computer_Choice == "0" )or (User_Choice == "1" and Computer_Choice == "1") or (User_Choice == "2" and Computer_Choice == "2"):
    print("It's a Draw")
elif (User_Choice == "0" and Computer_Choice == "2") :
    print("User win")
elif (User_Choice == "1" and Computer_Choice == "0"):
    print("User win")
elif (User_Choice == "2" and Computer_Choice == "1"):
    print("User win")
else:
    print("Computer win")
