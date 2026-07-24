import random

def get_choices():
    player_choice = input("Enter a choice(rock,paper,scissors): ")
    options = ["rock", "paper","scissors"]
    computer_choice = random.choice(options)
    choices = {"Player" : player_choice, "Computer" : computer_choice}
    return choices

def check_win(pl,co):
    print(f"You chose {pl} and computer chose {co}")
    if pl == co:
     return "It's a tie!"
    elif pl == "rock":  
      if co == "scissors":
         return "Rock smashes scissors, You WIN!!!"
      else:
         return "Paper covers rock! You Lose!!!"
    elif pl == "paper":  
      if co == "rock":
         return "Paper covers rock! You WIN!!!"
      else:
         return "Scissors cuts paper! You Lose!!!"
    elif pl == "scissors":  
      if co == "paper":
         return "Scissors cuts paper! You WIN!!!"
      else:
         return "Rock smashes scissors! You Lose!!!"
    
   
choices = get_choices()
p_choice = choices["Player"]
c_choice = choices["Computer"]    
Win= check_win(p_choice,c_choice)
print(Win)

# is and in operator python specific operators



