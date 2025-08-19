# RANDOM MODULE TO MAKE THE BOT PLAY THE GAME.
import random

# FUCNTION TO DISPLAY THE TIC-TAC-TOE BOARD IN THE TERMINAL ITSELF.
def display_board(overwrite=False, player_status=True, user_input=0, user_choice=" "):
   
    # player_status: TRUE IF THE PLAYER PLAYS, FALSE IF BOT PLAYS.
    # user_input: DESIRED POSITION OF THE USER.
    # user_choice: USER IS USING "x" OR "o".

    # UPDATING "x" OR "o" IN THE BOARD. DEPENDS UPON THE POSITION GIVEN.
    if user_input == 0:
        pass
    elif user_input in list(range(1,4))  :
        if list1[user_input - 1].lower() == "x" or list1[user_input - 1].lower() == "x":
            print("OCCUPIED CHOOSE SOMETHING ELSE")
            overwrite = True
        else:
            list1[user_input - 1] = user_choice.upper()
            overwrite = False

    elif user_input in list(range(4,7))  :
        if list2[user_input - 4].lower() == "x" or list2[user_input - 4].lower() == "x":
            print("OCCUPIED CHOOSE SOMETHING ELSE")
            overwrite = True
        else:
            list2[user_input - 4] = user_choice.upper()
            overwrite = False

    elif user_input in list(range(7,10))  :
        if list3[user_input - 7].lower() == "x" or list3[user_input - 7].lower() == "x":
            print("OCCUPIED CHOOSE SOMETHING ELSE")
            overwrite = True
        else:
            list3[user_input - 7] = user_choice.upper()
            overwrite = False

    # PRINTS THE BOARD IF USER GIVES THE POSITION, ELSE JUST UPDATES THE BOARD.
    if player_status:
        print(list1)
        print(list2)
        print(list3)
    else:
        pass

    # RETURNS THE UPDATED LIST
    return list(list1), list(list2), list(list3), overwrite

# DECIDING IF THE USER WANTS "x" OR "o" AS REPRESENTATION
def user_choice():

    # SETTING UP THE VARIABLE TO STORE THE USER'S CHOICE
    user_choice = ""

    valid = True

    # LOOP CHECKS IF THE INPUT IS VALID OR NOT
    while valid:

        user_choice = input("Please choose from X or O: ")

        if len(user_choice) > 1 or not(user_choice.lower() in ["x", "o"]):
            print("INVAILD INPUT! TRY AGAIN!")
        else:
            print(f"Great! Your choice is '{user_choice.upper()}'")
            
            while valid:

                # CONFIRMING IF THE USER IS FINAL ON THIER DECISION.
                confirmation = input("Please give your confirmation (y/n): ")

                if confirmation.lower() == "y":
                    print("Alright! Let's Begin!!")
                    print(f"Your choice is '{user_choice.upper()}'")
                    valid = False
                elif confirmation.lower() == "n":
                    user_choice = input("Please choose from X or O: ")
                elif confirmation.lower() not in ["y", 'n']:
                    print("INVALID INPUT! PLEASE TRY AGAIN!")
                else:
                    pass

    # RETURNS THE USER'S FINAL CHOICE.
    return user_choice

# TAKES AND PROCESSES THE DESIRED POSITION OF THE USER.
def user_input():

    valid = True

    ls = [ "1", "2", "3", "4", "5", "6", "7", "8", "9"]

    # user_position = ""

    while valid:

        user_position = input("Please give us your position: ")

        if not user_position.isdigit():
            print("INVALID INPUT! PLEASE TRY AGAIN!")
        elif user_position not in ls:
            print("Please select a number from 1 to 9")
        else:
            print(f"Great! Your position is '{user_position}'")
            user_position = int(user_position)
            valid = False

    return user_position

def win_check(list1, list2, list3, user_input):

    win = True

    # VERTICAL CHECKING

    if list1[0].lower() == list2[0].lower() == list3[0].lower() == user_input:
        win = False
    elif list1[1].lower() == list2[1].lower() == list3[1].lower() == user_input:
        win = False
    elif list1[2].lower() == list2[2].lower() == list3[2].lower() == user_input:
        win = False

    # HORIZONTAL CHECKING

    elif list1[0].lower() == list1[1].lower() == list1[2].lower() == user_input:
        win = False
    elif list2[0].lower() == list2[1].lower() == list2[2].lower() == user_input:
        win = False
    elif list3[0].lower() == list3[1].lower() == list3[2].lower() == user_input:
        win = False

    # DIAGONAL CHECKING 

    elif list1[0].lower() == list2[1].lower() == list3[2].lower() == user_input:
        win = False
    elif list1[2].lower() == list2[1].lower() == list3[0].lower() == user_input:
        win = False

    # NO WIN

    else:
        pass

    return win

def bot_play(bot_list, bot_pref):
    pass
    
    random.shuffle(bot_list)

    bot_position = random.choice(bot_list)

    bot_list.remove(bot_position)

    display_board(False, False, bot_position, bot_pref)

def bot_win_check(list1, list2, list3, bot_preference):

    win = True

    # VERTICAL CHECKING

    if list1[0].lower() == list2[0].lower() == list3[0].lower() == bot_preference:
        win = False
    elif list1[1].lower() == list2[1].lower() == list3[1].lower() == bot_preference:
        win = False
    elif list1[2].lower() == list2[2].lower() == list3[2].lower() == bot_preference:
        win = False

    # HORIZONTAL CHECKING

    elif list1[0].lower() == list1[1].lower() == list1[2].lower() == bot_preference:
        win = False
    elif list2[0].lower() == list2[1].lower() == list2[2].lower() == bot_preference:
        win = False
    elif list3[0].lower() == list3[1].lower() == list3[2].lower() == bot_preference:
        win = False

    # DIAGONAL CHECKING 

    elif list1[0].lower() == list2[1].lower() == list3[2].lower() == bot_preference:
        win = False
    elif list1[2].lower() == list2[1].lower() == list3[0].lower() == bot_preference:
        win = False

    # NO WIN

    else:
        pass

list1 = [" ", " ", " "] 
list2 = [" ", " ", " "]
list3 = [" ", " ", " "]

positions_list = [1,2,3,4,5,6,7,8,9]

list1, list2, list3, overwrite = display_board()
user_preference = user_choice()
bot_preference = ""
win = True
overwrite = False

if user_preference.lower() == "x":
    bot_preference = "o"
else:
    bot_preference = "x" 

user_position = 0

print(bot_preference)

bot_win = True

while win or bot_win:

    print("IN LOOP")
    user_position = user_input()
    display_board(False, True, user_position, user_preference)
    win = win_check(list1, list2, list3, user_preference)
    
    if win == False:
        print("CONGRAGULATIONS! YOU WON!")
        break
    
    if bot_win == False:
        print("OOPS! YOU LOST!")
        break

    if len(positions_list) == 0:
        print("MATCH DRAW!!")
        break
    else:
        pass

    if user_position in positions_list:
        positions_list.remove(user_position)
    else:
        print("THIS PLACE IS OCCUPIED. CHOOSE AGAIN!")

    bot_play(positions_list, bot_preference)
    bot_win = bot_win_check(list1, list2, list3, bot_preference)
    
    