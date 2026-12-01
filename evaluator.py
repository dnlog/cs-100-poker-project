from itertools import combinations
# Takes the combinations function from itertools library to generate all possible 5-card combinations from the player's 7 available cards.

def score5Cards(fiveCards):
    # Evaluates a specific 5-card hand and returns a tuple score: (handRankCategory, tieBreakerRanks)
    # (Higher tuples automatically beat lower tuples in Python)

    # Extract ranks (0-12) and suits (0-3) using modulo (%) and integer division (//)
    ranks = sorted([c % 13 for c in fiveCards], reverse=True)
    suits = [c // 13 for c in fiveCards]

    # Check Flush: all 5 suits are identical
    isFlush = len(set(suits)) == 1

    # Check Straight: 5 unique ranks where highest minus lowest equals 4
    uniqueRanks = sorted(set(ranks), reverse=True)
    isStraight = (len(uniqueRanks) == 5) and (uniqueRanks[0] - uniqueRanks[-1] == 4)

    # Edge case: Ace-low straight (A-2-3-4-5 -> ranks)
    if uniqueRanks == [12, 3, 2, 1, 0]:  # Ace counts as high (12) for tie-breaking
        isStraight = True
        ranks = [3, 2, 1, 0, -1]  # Ace counts as low (1) for tie-breaking

    # Count how many times each rank appears (for pairs, trips, quads)
    counts = {}
    for r in ranks:
        counts[r] = counts.get(r, 0) + 1

    # Sort frequencies from highest count to lowest (e.g., Full House =)
    freqSorted = sorted(counts.items(), key=lambda item: (item[1], item[0]), reverse=True)
    pattern = [count for rank, count in freqSorted]
    orderedRanks = [rank for rank, count in freqSorted]

    # Return category rank (8 down to 0) + tie-breaker list
    if isStraight and isFlush:
        return (8, ranks)          # Straight Flush
    elif pattern == [4, 1]:
        return (7, orderedRanks)  # Four of a Kind
    elif pattern == [3, 2]:
        return (6, orderedRanks)  # Full House
    elif isFlush:
        return (5, ranks)          # Flush
    elif isStraight:
        return (4, ranks)          # Straight
    elif pattern == [3, 1, 1]:
        return (3, orderedRanks)  # Three of a Kind
    elif pattern == [2, 2, 1]:
        return (2, orderedRanks)  # Two Pair
    elif pattern == [2, 1, 1, 1]:
        return (1, orderedRanks)  # One Pair
    else:
        return (0, ranks)          # High Card


def evaluate7Cards(sevenCards):
    # Tests all 21 possible 5-card combinations from a player's 7 available cards and returns the highest possible hand score.
    bestScore = (-1, [])

    # Loop through every 5-card combination out of the 7 cards
    for combo in combinations(sevenCards, 5):
        currentScore = score5Cards(combo)
        if currentScore > bestScore:
            bestScore = currentScore

    return bestScore
