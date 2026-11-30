import random

def createDeck():
    """
    Builds a standard 52-card deck using nested loops and integer math,
    then shuffles it randomly.
    """
    # STEP 1: Initialize empty list
    deck = []

    # STEP 2: Outer Loop for 4 Suits (Diamond: suit < 4)
    for suit in range(4):
        
        # STEP 3: Inner Loop for 13 Ranks (Diamond: rank < 13)
        for rank in range(13):
            
            # STEP 4: Calculate unique card ID (0 to 51) using math
            card = (suit * 13) + rank
            deck.append(card)

    # STEP 5: Randomize the order of cards in place
    random.shuffle(deck)

    # STEP 6: Return the shuffled deck
    return deck


def formatCard(cardInt):
    """
    Helper function using integer division (//) and modulo (%) math
    to convert a card number (0-51) into a readable string like 'Ace of Spades'.
    """
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]

    suitName = suits[cardInt // 13]  # Integer division gives 0, 1, 2, or 3
    rankName = ranks[cardInt % 13]   # Modulo gives remainder 0 through 12

    return f"{rankName} of {suitName}"
