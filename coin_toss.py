

from random import choice, randint, shuffle

coin = choice(["Heads", "Tails"])
print(coin)

number = randint(1, 10)
print(number)

dice = randint(1, 6)
print(dice)

cards = randint(1, 13)
print(cards)

deck = ["Spades", "Hearts", "Diamonds", "Clubs"]
shuffle(deck)
for card in deck:
    print(card)


