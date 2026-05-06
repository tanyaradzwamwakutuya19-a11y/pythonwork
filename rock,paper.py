random=()
def game ():
    choices =['rock','paper','scissors']
    computer = random.choice (choices)
    player = input ("rock, paper, scissors")

    if player not in choices :
        print ("invalid")
        game()
        
        print (f"you chose {player}")
        if player == computer :
            print ("its a game")
        elif player == 'rock':
         if computer == 'scissors':
            print ("rock hits scissors")
        else:
            print("paper covers rock")
    elif player == 'paper':
        if computer == 'rock':
            print ('paper covers rock')
        else:
            print ('scissors cuts paper')
    elif player == 'scissors':
        if computer == 'paper':
            print ('scissors cuts paper')
        else :
            print ('rock hits scissors')
