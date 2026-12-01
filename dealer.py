import random
from cards import createDeck, formatCard
from evaluator import evaluate7Cards


class Dealer:
    # The game manager (dealing cards, tracking the pot/stages) and computer opponent
    def __init__(self, name, chips):
        self.name = name
        self.chips = chips
        self.hand = []
        self.isFolded = False
        self.pot = 0

    def getDealerAction(self, currentBet):
        # Automates the Dealer's betting choice using random probabilities and conditional math
        # If there is no bet to match, Dealer checks or makes a small bet
        if currentBet == 0:
            if random.random() < 0.3 and self.chips >= 50:  # 30% chance to bet 50
                self.chips -= 50
                print("Dealer bets 50.")
                return 50
            print("Dealer checks.")
            return 0

        # If facing a bet, Dealer decides randomly to call or fold
        roll = random.random()
        if roll < 0.8:  # 80% chance to call
            callAmt = min(currentBet, self.chips)
            self.chips -= callAmt
            print(f"Dealer calls {callAmt}.")
            return callAmt
        else:  # 20% chance to fold
            self.isFolded = True
            print("Dealer folds!")
            return 0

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
            playerBet = humanPlayer.get_action(current_bet=0)
            self.pot += playerBet

            # Short-circuit check: if human folded, Dealer wins immediately
            if humanPlayer.isFolded:
                self.chips += self.pot
                print(f"Dealer wins the pot of {self.pot}!")
                return

            dealerBet = self.getDealerAction(currentBet=playerBet)
            self.pot += dealerBet

            # Short-circuit check: if Dealer folded, Human wins immediately
            if self.isFolded:
                humanPlayer.chips += self.pot
                print(f"You win the pot of {self.pot}!")
                return

        # 4. Showdown: Evaluate both 7-card pools using evaluator.py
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
