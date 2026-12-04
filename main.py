import random

logo = "========== BLACKJACK =========="

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def deal():
    return random.choice(cards)

def calculate_score(hand):
    score = 0
    for card in hand:
        score += card
    while score > 21 and 11 in hand:
        hand.remove(11)
        hand.append(1)
        score = sum(hand)

    return score

def compare(computer, player):

    if computer > 21 and player > 21:
        print("You and computer both busted!")

    elif player > 21 and computer <= 21:
        print("You busted, computer wins!")

    elif player <= 21 and computer > 21:
        print("Computer busted, you win!")

    elif  computer > player:
        print("You lose, computer wins!")

    elif computer < player:
        print("You win!")

    elif computer == player:
        print("It's a draw, everyone wins!")

game_on = input("Do you want to play blackjack? y/n").lower()

if game_on == "y":
    game_on = True
else:
    game_on = False

while game_on:
    print(logo)

    user_cards = []
    computer_cards = []

    for _ in range(2):
        user_cards.append(deal())
        computer_cards.append(deal())

    print(f"Computer's first card: {computer_cards[0]}")

    user_turn = True
    while user_turn:
        user_score = calculate_score(user_cards)
        print(f"Your cards: {user_cards}, score: {user_score}")

        if user_score > 21:
            user_turn = False
        else:
            hit = input("Do you want another card? y/n").lower()
            if hit == "y":
                user_cards.append(deal())
                user_score = calculate_score(user_cards)
            else:
                user_turn = False

    computer_score = calculate_score(computer_cards)
    while computer_score < 17:
        computer_cards.append(deal())
        computer_score = calculate_score(computer_cards)

    print(f"Computer's cards: {computer_cards}, score: {computer_score}")

    compare(computer_score, user_score)


    keep_playing = input("Do you want to play another game? y/n").lower()
    if keep_playing == "n":
        game_on = False




