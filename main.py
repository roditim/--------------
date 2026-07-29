import random

SUITS = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __repr__(self):
        return f"{self.rank} of {self.suit}"

    def rank_value(self):
        return RANKS.index(self.rank)

class Deck:
    def __init__(self):
        self.cards = [Card(s, r) for s in SUITS for r in RANKS]
        random.shuffle(self.cards)

    def draw(self):
        if not self.cards:
            raise ValueError("No more cards in the deck!")
        return self.cards.pop()

def get_input(prompt, valid_fn):
    while True:
        ans = input(prompt).strip().lower()
        if valid_fn(ans):
            return ans

def riding_the_bus():
    print("Welcome to Riding the Bus!")
    print("Answer the questions about the cards. If you get one wrong, you drink!")

    deck = Deck()
    bus_cards = []
    
    # First round: Red or Black
    card = deck.draw()
    guess = get_input("Red or Black? (red/black): ", lambda x: x in ["red", "black"])
    is_red = card.suit in ['Hearts', 'Diamonds']
    if (is_red and guess == "red") or (not is_red and guess == "black"):
        print(f"Correct! The card was {card}.")
    else:
        print(f"Wrong! The card was {card}. Drink!")
    bus_cards.append(card)

    # Second round: Higher or Lower
    card2 = deck.draw()
    prev_card = bus_cards[-1]
    guess = get_input(f"Higher or Lower than {prev_card}? (higher/lower): ", lambda x: x in ["higher", "lower"])
    if ((card2.rank_value() > prev_card.rank_value() and guess == "higher") or
        (card2.rank_value() < prev_card.rank_value() and guess == "lower")):
        print(f"Correct! The card was {card2}.")
    else:
        print(f"Wrong! The card was {card2}. Drink!")
    bus_cards.append(card2)

    # Third round: Inside or Outside
    card3 = deck.draw()
    min_val = min(bus_cards[0].rank_value(), bus_cards[1].rank_value())
    max_val = max(bus_cards[0].rank_value(), bus_cards[1].rank_value())
    guess = get_input(f"Inside or Outside of {bus_cards[0]} and {bus_cards[1]}? (inside/outside): ",
                      lambda x: x in ["inside", "outside"])
    in_range = min_val < card3.rank_value() < max_val
    if (in_range and guess == "inside") or (not in_range and guess == "outside"):
        print(f"Correct! The card was {card3}.")
    else:
        print(f"Wrong! The card was {card3}. Drink!")
    bus_cards.append(card3)

    # Fourth round: Pick a suit
    card4 = deck.draw()
    guess = get_input("Pick a suit (hearts/diamonds/clubs/spades): ",
                      lambda x: x in [s.lower() for s in SUITS])
    if guess == card4.suit.lower():
        print(f"Correct! The card was {card4}.")
    else:
        print(f"Wrong! The card was {card4}. Drink!")
    bus_cards.append(card4)

    print("\nTime to ride the bus!")
    print("A pyramid of cards will be laid out. Guess correctly to move on. Wrong guesses mean you drink!")

    # Lay out a pyramid 5-4-3-2-1 (default layout)
    pyramid = []
    index = 0
    for row in range(5, 0, -1):
        pyramid.append([deck.draw() for _ in range(row)])

    for i, row in enumerate(pyramid):
        print(f"\nRow {i + 1} ({len(row)} cards):")
        for j, card in enumerate(row):
            guess = get_input(f"Card {j+1} in row {i+1}: Red or Black? (red/black): ", lambda x: x in ["red", "black"])
            is_red = card.suit in ['Hearts', 'Diamonds']
            if (is_red and guess == "red") or (not is_red and guess == "black"):
                print(f"Correct! The card was {card}. Move on!")
            else:
                print(f"Wrong! The card was {card}. Drink!")

    print("\nYou've finished Riding the Bus!")
    print("Game over.")

if __name__ == "__main__":
    riding_the_bus()