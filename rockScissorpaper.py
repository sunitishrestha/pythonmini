import random  #function to generate random number nd makes random choices
item_list=['rock','scissor','paper']

user_choice=input("enter you choice  rock,paper,scissor:")
computer_choise=random.choice(item_list)

print(f"user choice={user_choice},computer choise={computer_choise}")

if user_choice == computer_choise:
    print("its a tie")

elif user_choice == 'rock':
    if computer_choise == 'scissor':
        print("user wins")
    else:
        print("computer wins")

elif user_choice ==' scissor':
    if computer_choise == 'paper':
        print("user wins")
    else:
        print("computer wins")

elif user_choice == 'paper':
    if computer_choise == 'rock':
        print("user wins")
    else:
        print("computer wins")
