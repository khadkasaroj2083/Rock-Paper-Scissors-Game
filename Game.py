def welcome_message():
    print("Welcome to the Game\n")
    print("Before starting let's learn some rule.\n")
    print("----------------------------Rules------------------------------------------\n")
    print("1.If rock and scissors collide then rock wins.\n")
    print("2.If rock and paper collide then paper wins.\n")
    print("3.If scissors and paper collide then scissors wins.\n")
    print("Now let's Start game. Best of luck!!!\n")
    print("------------------------------------------------------------------------------------------------------\n")



def Auto_generate():
    import random
    computer =random.choice(("rock","paper","scissors"))
    return computer

def play_game(computer):
    while True:
        print("-------------------------------------------------------------------------------------------------------------\n")
        print("1.rock\n")
        print("2.scissors\n")
        print("3.paper\n")
        choose = input("What do you want to choose: ")
        if choose == "1":
            if computer == "rock":
                print(f"You choose rock and computer choose {computer}")
                print("Result = Draw")
            elif computer == "paper":
                print(f"You choose ock and computer choose {computer}")
                print("Result = Lose")
            else:
                print(print(f"You choose rock and computer choose {computer}"))
                print("Result = Win")
        elif choose == "2":
            if computer == "rock":
                print(f"You choose scissors and computer choose {computer}")
                print("Result = Lose")
            elif computer == "paper":
                print(f"You choose scissors and computer choose {computer}")
                print("Result = Win")
            else:
                print(print(f"You choose scissors and computer choose {computer}"))
                print("Result = Draw")
        elif choose == "3":
            if computer == "rock":
                print(f"You choose paper and computer choose {computer}")
                print("Result = Win")
            elif computer == "paper":
                print(f"You choose paper and computer choose {computer}")
                print("Result = Draw")
            else:
                print(f"You choose paper and computer choose {computer}")
                print("Result = Lose")
        elif choose == "4":
            print("Exiting........")
            print("Thank you for playing.")
            return
        else:
            print("Number > 4 and Letters are not allowed. Try again ")

welcome_message()
computer = Auto_generate()
play_game(computer)