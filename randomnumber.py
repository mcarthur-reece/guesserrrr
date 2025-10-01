import random 


computer_guess = random.randint(1,10)

user_guess = int(input("Whats your choice\n"))
guess_count = 1

# else:
#     print("guess again")
while user_guess != computer_guess and guess_count < 3:
    guess_count += 1
    if user_guess > computer_guess:
        print("user guess too high")
    else:
        print("Us\ne\n\\m\m\m\n\n\n\n\\nr guess too low")
    if user_guess == 99:
        break
    
    
    user_guess = int(input("guess again\t")) #this means take the user guess
    
if computer_guess == user_guess:
    print(f"You win the correct guess is {computer_guess}, you guess in this {guess_count}")
    
else:
    print(f"You lose, the computers guess was {computer_guess}")
    
    