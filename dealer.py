import random
from cards import createDeck, formatCard
from evaluator import evaluate7Cards


class Dealer:
    # The game manager (dealing cards, tracking the pot/stages) and computer opponent

    def __init__(self, name, chips, difficulty="medium"):
        self.name = name
        self.chips = chips
        self.difficulty = difficulty  # Stores "easy", "medium", or "hard"
        self.hand = []
        self.isFolded = False
        self.pot = 0

    def getDealerAction(self, currentBet, communityCards):
        # Evaluate current hand strength (0 = High Card, 1 = Pair, 2+ = Two Pair or better)
        availableCards = self.hand + communityCards
        if len(availableCards) >= 5:
            handRank = evaluate7Cards(availableCards)[0]
        else:
            # Pre-flop check: see if hole cards are a pair or contain a Face Card/Ace (rank >= 9)
            r1 = self.hand[0] % 13
            r2 = self.hand[1] % 13
            handRank = 1 if (r1 == r2 or r1 >= 9 or r2 >= 9) else 0

        # EASY DIFFICULTY (purely random decisions)
        if self.difficulty == "easy":
            if currentBet == 0:
                print("Dealer checks.")
                return 0
            if random.random() < 0.75:  # Blindly calls 75% of the time
                callAmt = min(currentBet, self.chips)
                self.chips -= callAmt
                print(f"Dealer calls {callAmt}.")
                return callAmt
            self.isFolded = True
            print("Dealer folds!")
            return 0

        # MEDIUM & HARD DIFFICULTY (uses handRank math for decisions)
        if currentBet == 0:
            # Bet if holding a decent hand (or occasionally bluff on Hard mode)
            bluffChance = 0.25 if self.difficulty == "hard" else 0.05
            if (handRank >= 1 or random.random() < bluffChance) and self.chips >= 50:
                bet = 100 if (self.difficulty == "hard" and handRank >= 2) else 50
                bet = min(bet, self.chips)
                self.chips -= bet
                print(f"Dealer bets {bet}.")
                return bet
            print("Dealer checks.")
            return 0
        else:
            # Facing a bet: fold weak hands if the bet is large on Hard mode
            if self.difficulty == "hard" and handRank == 0 and currentBet > 100:
                self.isFolded = True
                print("Dealer folds!")
                return 0
            callAmt = min(currentBet, self.chips)
            self.chips -= callAmt
            print(f"Dealer calls {callAmt}.")
            return callAmt

    def startHandCycle(self, humanPlayer):
        # Runs one full hand of Texas Hold'em across all 4 betting stages.
        # 1. Reset hand states and build/shuffle a fresh deck
        deck = createDeck()
        self.pot = 0
        self.isFolded = False
        humanPlayer.isFolded = False
        communityCards = []

        # 2. Deal 2 hole cards each using .pop()
        humanPlayer.hand = [deck.pop(), deck.pop()]
        self.hand = [deck.pop(), deck.pop()]

        print("\n--- New Hand Dealt ---")
        print("Your Hole Cards:", [formatCard(c) for c in humanPlayer.hand])

        # 3. Loop through the 4 Texas Hold'em stages
        stages = ["Pre-Flop", "Flop", "Turn", "River"]

        for stage in stages:
            # Deal community cards based on current stage
            if stage == "Flop":
                communityCards.extend([deck.pop(), deck.pop(), deck.pop()])
            elif stage in ["Turn", "River"]:
                communityCards.append(deck.pop())

            print(f"\n=== {stage} | Pot: {self.pot} ===")
            if communityCards:
                print("Board:", [formatCard(c) for c in communityCards])

            # Human acts first, then Dealer responds
            playerBet = humanPlayer.getAction(current_bet=0)
            self.pot += playerBet

            # Short-circuit check; if human folds, Dealer wins immediately
            if humanPlayer.isFolded:
                self.chips += self.pot
                print(f"Dealer wins the pot of {self.pot}!")
                return

            dealerBet = self.getDealerAction(currentBet=playerBet, communityCards=communityCards)
            self.pot += dealerBet

            # Short-circuit check; if Dealer folds, Human wins immediately
            if self.isFolded:
                humanPlayer.chips += self.pot
                print(f"You win the pot of {self.pot}!")
                return

        # 4. SHOWDOWN MODE: Evaluates both 7-card pools using evaluator.py
        print("\n=== SHOWDOWN ===")
        print("Dealer's Cards:", [formatCard(c) for c in self.hand])

        playerScore = evaluate7Cards(humanPlayer.hand + communityCards)
        dealerScore = evaluate7Cards(self.hand + communityCards)

        # Compare numeric scores to award the pot
        if playerScore > dealerScore:
            humanPlayer.chips += self.pot
            print(f"You win the showdown and take {self.pot} chips!")
        elif dealerScore > playerScore:
            self.chips += self.pot
            print(f"Dealer wins the showdown and takes {self.pot} chips!")
        else:
            # Split the pot using integer division math
            split = self.pot // 2
            humanPlayer.chips += split
            self.chips += split
            print("It's a tie! Pot is split.")
