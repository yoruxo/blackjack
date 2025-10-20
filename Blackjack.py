import random
playerIn = True
dealerIn = True

#introduction
print("Welcome to Blackjack!")

#cards
cards = [2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 8, 8, 8, 8, 9, 9, 9, 9, 'A', 'J', 'Q', 'K', 'A', 'J', 'Q', 'K', 'A', 'J', 'Q', 'K', 'A', 'J', 'Q', 'K']
player_hand = []
dealer_hand = []

#deal cards
def deal_cards(turn):
    card = random.choice(cards)
    turn.append(card)
    cards.remove(card)

#calculate total of hand
def total(turn):
    total = 0
    ace_11 = 0
    face = ['J', 'Q', 'K']
    for card in turn:
        if card in range(1,11):
            total += card
        elif card in face:
            total +=10
        else:
            total += 11
            ace_11 += 1
    while ace_11 and total > 21:
        total -=10
        ace_11 -=1
    return total

#check for winner
def show_dealer_hand():
    if len(dealer_hand) == 2:
        return dealer_hand[0]
    elif len(dealer_hand) > 2:
        return dealer_hand[0], dealer_hand[1]

#game loop
for _ in range(2):
    deal_cards(dealer_hand)
    deal_cards(player_hand)

while playerIn or dealerIn:
    print(f"Dealer has {show_dealer_hand()} and X")
    print(f"You have {player_hand} for a total of {total(player_hand)}")
    if playerIn:
        stay_hit = input("Stay or Hit")
    if total(dealer_hand) > 16:
        dealerIn = False
    else:
        deal_cards(dealer_hand)
    if stay_hit == 'stay':
        playerIn = False
    else:
        deal_cards(player_hand)
    if total(player_hand) >= 21:
        break
    elif total(dealer_hand) >= 21:
        break

if total(player_hand) == 21:
    print(f"{player_hand} You hit blackjack! \n The dealer had {dealer_hand}.")
    print("You win!")
elif total(dealer_hand) == 21:
    print(f"The dealer hit blackjack with {dealer_hand}. \n You had {player_hand}.")
    print("You lose")
elif total(player_hand) > 21:
    print(f"You have {player_hand}, you bust! The dealer wins! \n the dealer had {dealer_hand}.")
elif total(dealer_hand) > 21:
    print(f"The dealer had {dealer_hand} and busted. \n You Win! You had {player_hand}.")
elif total(player_hand) > total(dealer_hand) and total(player_hand) < 21:
    print(f"You had {player_hand} and the dealer had {dealer_hand}. \n You win!")
elif total(dealer_hand) > total(player_hand) and total(dealer_hand) < 21:
    print(f"You had {player_hand} and the dealer had {dealer_hand}. \n You lose")