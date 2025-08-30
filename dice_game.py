import random
print("----Welcome to the Dice Game----")

while True:
    
    
    #player1
    
    player1=input("Player1 Roll the Dice(y/n): ")
    if player1.lower()=='y':
        die1=random.randint(1,6)
        die2=random.randint(1,6)
        result1=die1+die2
        print(f"Player 1 rolled ({die1}, {die2}) → Total = {result1}")
        
    elif player1.lower()=='n':
        print("Thank you for playing!")
        break
    else:
        print("Invalid Choice!")
    
    
    #player2    
    player2=input("Player2 Roll the Dice(y/n): ")
    if player2.lower()=='y':
        die3=random.randint(1,6)
        die4=random.randint(1,6)
        result2=die3+die4
        print(f"Player 2 rolled ({die3}, {die4}) → Total = {result2}")
        
    elif player2.lower()=='n':
        print("Thank you for playing!")
        break
    else:
        print("Invalid Choice!")
        
    if result1>result2:
        print("player1 won")
    elif result1==result2:
        print("Draw")
    else:
        print("player2 won")
        
    