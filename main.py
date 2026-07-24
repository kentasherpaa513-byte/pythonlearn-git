import random

def get_choices():
    player_choice = input("Enter a choice(rock,paper,scissorsr): ")
    options = ["rock", "paper","scissors"]
    computer_choice = random.choice(options)
    choices = {"Player" : player_choice, "Computer" : computer_choice}
    return choices

def check_win(pl,co):
    print(f"You chose {pl} and computer chose {co}")
    if pl == co:
     return "It's a tie!"
    elif pl == "rock" and co == "paper":
       return "Computer Wins"
    elif pl == "rock" and co == "scissors" :
       return "Player Wins"  
    elif pl == "paper" and co == "scissors" :
       return "Computer Wins"  
    elif pl == "paper" and co == "rock" :
       return "Player Wins"  
    elif pl == "scissors" and co == "rock" :
       return "Computer Wins"  
    elif pl == "scissors" and co == "paper" :
       return "Player Wins"  
      
choices = get_choices()
p_choice = choices["Player"]
c_choice = choices["Computer"]    
Win= check_win(p_choice,c_choice)
print(Win)

# is and in operator python specific operators



