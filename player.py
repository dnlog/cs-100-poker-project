class Player:
    # Represents the human player; tracks their chip stack, hole cards, and validates their betting actions with conditionals and loops.
    def __init__(self, name, chips):
        self.name = name
        self.chips = chips
        self.hand = []
        self.isFolded = False

    def getAction(self, current_bet):
        # Prompts user for a decision (Fold, Call, or Raise) and uses a while loop + if/elif/else statements to validate the chip math.
        # Loop until the player enters a valid move
        while True:
            print(f"\n[{self.name}'s Turn] Chips: {self.chips} | Bet to match: {current_bet}")
            choice = input("Choose action (fold / call / raise): ").strip().lower()

            # CHOICE 1: Fold
            if choice == "fold":
                self.isFolded = True
                print(f"{self.name} folds.")
                return 0  # 0 chips added to pot

            # CHOICE 2: Call
            elif choice == "call":
                # Math check: if bet exceeds chips, go all-in with remaining stack
                callAmount = min(current_bet, self.chips)
                self.chips -= callAmount
                print(f"{self.name} calls {callAmount}.")
                return callAmount

            # CHOICE 3: Raise
            elif choice == "raise":
                raiseAmount = int(input("Enter total bet amount: "))

                # Conditional validation: must beat current bet and fit within chip stack
                if raiseAmount > current_bet and raiseAmount <= self.chips:
                    self.chips -= raiseAmount
                    print(f"{self.name} raises to {raiseAmount}!")
                    return raiseAmount
                else:
                    print("Invalid raise! Must be higher than current bet and within your chips.")

            # Catch-all for typos
            else:
                print("Invalid input. Please type 'fold', 'call', or 'raise'.")
