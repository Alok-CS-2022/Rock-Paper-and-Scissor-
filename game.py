import random 
money = True
print("Welcome to the program")
print("First to win 3 rounds wins the game")

choices = ["rock" , "paper" , "scissors"]
player_score = 0 
computer_score = 0

while player_score < 3 and computer_score < 3:
    print(f"Score : You {player_score} - Computer {computer_score}")
    
    player_choice = input("Enter rock , paper or scissors : ").lower()
    
    if player_choice not in choices:
        print("Invalid choice ! Please try again.")
        continue
        
    computer_choice = random.choice(choices)
    print(f"Computer chose : {computer_choice}")
    
    if player_choice == computer_choice:  # FIXED: Remove extra space
        print("It's a tie!")
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "paper" and computer_choice == "rock") or \
         (player_choice == "scissors" and computer_choice == "paper"):
        print("You win this round!")
        player_score += 1
    else: 
        print("Computer wins this round!")
        computer_score += 1
if player_score > computer_score:
    print("You won the game")
else: 
    print("Computer won the game")
  
  
while True:
        status = input("Press 1 to continue or 0 to exit: ")
        if status == "1":
            break
        elif status == "0":
            print("Program ends")
            money = False
            break
        else:
            print("Invalid number entered")