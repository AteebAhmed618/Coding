# import random

# # Setting the random word
# rand_words = [
#     "python", "jazz", "galaxy", "wizard", "oxygen", "nightmare",
#     "banana", "crystal", "phantom", "puzzle", "shadow", "robot",
#     "dragon", "voyage", "pumpkin", "echo", "castle", "frozen",
#     "guitar", "island", "jungle", "lava", "mystery", "ninja",
#     "orbit", "pirate", "quantum", "rocket", "spooky", "treasure"
# ]


# # Different variety in each game
# random.shuffle(rand_words)

# # Setting the word 
# guess_word = random.choice(rand_words)

# print(guess_word)

# for i in guess_word:
#     if guess_word.count(i) > 1:
#         guess_word = "print"
#     else:
#         continue

# print(guess_word)

# # Welcome message and rules
# #print("**Welcome to the hangman game**")
# #print("Lets take a quick look at the rules:")
# #print("1) You'll be given a random word and your task is to guess the word.")
# #print("2) You'll have 10 guesses to guess the correct word.")
# #print("3) Remember, invalid inputs are strictly not allowed! The game will end automatically if any invalid input is given!")
# #print("4) Alright, now that we're done with the rules, let's begin! Type 'Ready' to confirm:")

# character_list = [x.upper() for x in guess_word]
# print(character_list)
# # Setting player status(Just to make the game a little cooler)
# player_status = ""
# letter = ""

# # Setting up a counter for game loop
# counter = 0

# #displaying the game now
# display = [" _ "] * len(guess_word)

# while True:

#     player_status = input("Please give your conformation: ")

#     if player_status.lower() == "ready":
#         print("Let's begin now!!")

#         # displaying the game now
#         display = [" _ "] * len(guess_word)
#         print(display)

#         while counter < 10:

#             if letter.isalpha() and len(letter) == 1:
                
#                 # Setting up a letter variable to take user's guess
#                 letter = input("Please guess a letter: ")

#                 if display == character_list:
#                     print("LULLAPATHY!")
#                     break
                
#                 if letter.upper() in character_list:
#                     print("Well Done!")
#                     display[guess_word.index(letter)] = letter.upper()
#                     print(display)
#                     print(character_list)
#                     print
#                     counter += 1
#                     letter = input("Please guess a letter: ")
#                     print(counter)
#                 else:
#                     print("WRONG!")
#                     letter = input("Please guess a letter: ")
#                     counter += 1
#                     print(counter)
                    
#             else:
#                 print("Invalid input! Try again")
#                 letter = input("Please guess a letter: ")
#         break
#     else:
#         print("Please type 'ready'")
#         continue

# # while True:

# #     player_status = input("Please type ready to start the game: ")

# #     if player_status.lower() == "ready":
# #         print("Alrighty, let's begin!")

# #         letter = input("Please guess a letter: ")

# #         if letter.isalpha() and len(letter) == 1:

# #             if letter.upper() in character_list:

# #                 display[guess_word.index(letter)] = letter.upper()
# #                 print(display)
# #                 letter = input("Please guess a letter: ")
# #                 counter += 1
# #                 print(counter)
# #             else:
# #                 print("Try again!")
# #                 break
# #         else:
# #             print("INVALID!")
# #             break

# #     else:
# #         print("INVALID INPUT!")
# #         continue
# def chutiya_user(user="Preet"):

#     if user.upper() == "DK":
#         print("BossDK")
#     else:
#         print(user + " chutiya hain")

# chutiya_user()

board = ["Ateeb"] * 9

print(f"{board[0]}")
