import random
#New New
#assign the lists needed
colorCards = ['Yello','Red','Blue','Green']
specialActionCards = ['Reverse','Skip','+2']
wildCards = ['Wild Card','Wild Draw 4']
carddecklist = []
player1 = []
player2 = []
discardDeck = []
card = []
name = str(input("Enter your name"))
#funtion for the deck
def deck():
    #loop through the length of the color list
    for cc in range(len(colorCards)):
        #counter
        number = 0
        #loop through the number cards
        for number in range(10):
            card = [colorCards[cc] , str(number)]
            #append once for the zero
            if number == 0:
                carddecklist.append(card)
                #append twice for 1-9 as they go in 2s
            else:
                carddecklist.append(card)
                carddecklist.append(card)
            number += 1
            
    # loop through the color cards again 
    for cc in range(len(colorCards)):
        #loop through the range of the special cards
        for sp in range(len(specialActionCards)):
            #assign card the variable the color and special action
            card = [colorCards[cc] , specialActionCards[sp]]
            carddecklist.append(card)
            carddecklist.append(card)
            #shuffle the carddecklist

        for wc in range(len(wildCards)):
            card = [wildCards[wc]," "]
            carddecklist.append(card)
            random.shuffle(carddecklist)
    return carddecklist

print(deck())
print("--------------------------------------------------------------------------------------------------------------")
amount = len(carddecklist)
print(amount)
#funtion to dish out to player 1
def player1cards():
    #random.shuffle(carddecklist)
    num = 0
    #loop through the cards in the deck
    for cards in range(len(carddecklist)):
        # give variable cards now the card in the index cards
        card = carddecklist[cards]
        # to ensure that we dish out 7 cards, condition to stop loop if the counter is = 7
        if num == 7:
            break
        else:
            #Add to the player 1 list then remove from the deck
            player1.append(card)
            carddecklist.pop(cards)
        num += 1
    return player1
print("Player 1 cards are :" + str(player1cards()))
print("--------------------------------------------------------------------------------------------------------------")
amount = len(carddecklist)
print(amount)
print("--------------------------------------------------------------------------------------------------------------")
#funtion for player 2
def player2cards():
    num = 0
    #shuffle the cards
    random.shuffle(carddecklist)
    #loop through the cards in the card deck
    for cards in range(len(carddecklist)):
        # for each card in the deck assign to card variable
        card = carddecklist[cards]
        #to ensure we dish out 7 cards, condition to stop for loop once counter is 7
        if num == 7:
            break
        else:
            #add card to player 2 list then remove from the deck
            player2.append(card)
            carddecklist.pop(cards)
        num += 1
    return player2
#shoe your player 2 cards and the remaining deck
print("Computer Deck of cards are :" + str(player2cards()))
print("--------------------------------------------------------------------------------------------------------------")
amount2 = len(carddecklist)
print(amount2)
print("--------------------------------------------------------------------------------------------------------------")

#discard deck
def discard():
    #usung range 1
    for cards in range(1):
        #assign a temp card from the carddeck
        card = carddecklist[cards]
        #use while to do you loop comparison instead of if so it loops and carries on shuffling if the condition is met
        while "Skip" in card or "+2" in card or "Wild Card" in card or "Wild Draw 4" in card or "Reverse" in card: 
            print("Can't draw a "+ str(card) + " please draw again")
            random.shuffle(carddecklist)
            discard()
            break
        #append to the discard deck then remove from the card deck     
        else:
            discardDeck.append(card)
            carddecklist.remove(card)
            break               
    return discardDeck

print(discard())
amount3 = len(carddecklist)
print(amount3)

def playingTurns():
    currentPlayer = "Player"
    
    while True:
        if len(player1) > 0:
            if currentPlayer == "Player":
                draworplay = str(input(name+" Draw or Play"))
                draworplay = draworplay.lower()
                if draworplay == "draw":
                    player1.append(carddecklist.pop())
                    print("Here are your cards: ",player1)
                    currentPlayer = "Computer"
                elif "+2" not in discardDeck[-1][0] or "Wild Draw 4" not in discardDeck[-1][1]:
                    choose = input(name+", Your hand is: "+str(player1)+"Play your card using indexing 0-6 ")
                    choose = int(choose)
                    chooselist = choose
                    chooselist = player1[choose]
                            # since list in a list, use the index of the first item in the player 1 card that is chosen by the index then compare the item at 
                            # index 0 with the item at index 0 of the discard pile list which is a list of a card then in the card compare with index 0 for color
                            # or index 1 for number
                    if chooselist[0] == discardDeck[-1][0] or chooselist[1] == discardDeck[-1][1] and discardDeck is not None:
                        played_card = chooselist
                        discardDeck.append(played_card)
                        player1.remove(chooselist)
                        print(discardDeck)
                        currentPlayer = "Computer"
                    elif "Wild Card" in chooselist[0] or "Wild Draw 4" in chooselist[0]:
                        choosecolor = str(input("Choose a color: "))
                        chooselist.pop(1)
                        chooselist.append(choosecolor)
                        discardDeck.append(chooselist)
                        player1.pop(choose)
                        print(discardDeck)  
                        currentPlayer = "Computer"
                    else:
                        print("Wrong Card please try again:")
                        currentPlayer = "Player"
                elif "+2" in discardDeck[-1][0] or "+2" in discardDeck[-1][1]:
                    player1.append(carddecklist.pop(0))
                    player1.append(carddecklist.pop(0))
                    print(" You drew 2, your hand is now ",player1)
                    currentPlayer = "Computer"
                elif "Wild Draw 4" in discardDeck[-1][0] or "Wild Draw 4" in discardDeck[-1][1]:
                    player1.append(carddecklist.pop(0))
                    player1.append(carddecklist.pop(0))
                    player1.append(carddecklist.pop(0))
                    player1.append(carddecklist.pop(0))
                    choosecolor = str(input("Choose a color: "))
                    for card in discardDeck[-1][1]:
                        discardDeck.append(choosecolor)
                        print(discardDeck)
                        
                        print(" You drew 4, your hand is now ",player1)
                        currentPlayer = "Computer" 
                elif "Wild Card" in discardDeck[-1][0] or "Wild Card" in str(discardDeck[-1][1]):
                    choosecolor = str(input("Choose a color: "))
                    for card in discardDeck[-1][0]:
                        discardDeck.append(choosecolor)
                        print(discardDeck)
                        currentPlayer = "Computer" 
                        return discardDeck     
            else:
                
                if len(player2) > 0:
                    if "+2" in str(discardDeck[-1][0]) or "+2" == str(discardDeck[-1][1]):
                        print("Computer, Playing")
                        player2.append(carddecklist.pop(0))
                        player2.append(carddecklist.pop(0))
                        print(" Computer drew 2, your hand is now ",player2)
                        print("This is the discard pile: ",discardDeck)
                        currentPlayer = "Player"
                        playingTurns()
                        break
                    elif "Wild Draw 4" in discardDeck[-1][0] or "Wild Draw 4" in str(discardDeck[-1][1]):
                        print("Computer, Playing")
                        player2.append(carddecklist.pop(0))
                        player2.append(carddecklist.pop(0))
                        player2.append(carddecklist.pop(0))
                        player2.append(carddecklist.pop(0))  
                        print(" Computer drew 4, your hand is now ",player2)
                        print("This is the discard pile: ",discardDeck)
                        currentPlayer = "Player" 
                        playingTurns()
                        break
                                
                        #elif "Wild Draw" in discardDeck[-1][0] or "Wild Draw" in discardDeck[-1][0]:
                         #   choosecolor = str(input("Choose a color: "))
                          #  for card in discardDeck[-1][1]:
                           #     discardDeck.append(choosecolor)
                            #    print(discardDeck)
                             #   currentPlayer = "Player" 
                            #break
                    
                    for card in player2:
                        cardholder = player2.index(card)
                        if card[0] == discardDeck[-1][0] or card[0] == discardDeck[-1][1] or "Wild Card" in card[0] or "Wild Draw 4" in card[0]:
                            if "Wild Card" in card[0] or "Wild Draw 4" in card[0]:
                                random.shuffle(colorCards)
                                print("Computer, Playing")
                                card.pop(1)
                                card.append(colorCards[0])
                                discardDeck.append(player2.pop(cardholder)) 
                                currentPlayer = "Player"
                                
                            else:
                                print("Computer, Playing")
                                discardDeck.append(player2.pop(cardholder)) 
                                print("Computer played card "+ str(card))
                                print("Card on top: ",discardDeck)
                                currentPlayer = "Player"
                                break
                    else:   
                        player2.append(carddecklist.pop(0))
                        print("Computer drew 1")
                        print("This is the discard pile: ",discardDeck)
                        playingTurns()
                        currentPlayer = "Player"
                        break   
                
                        
                else:
                    print("Game Over, Computer Wins")
        else:
            print(name, " wins, Game Over")
                    
 
playingTurns()       
        
        