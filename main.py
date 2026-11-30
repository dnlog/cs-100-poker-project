from player import Player
from dealer import Dealer

def displayRules():
#Prints a clear summary of Texas Hold'em rules using a single multi-line string.
    rules = """=======================================================
         WELCOME TO 1v1 TEXAS HOLD'EM POKER!
=======================================================
HOW TO PLAY:
1. Goal: Win all of the Dealer's chips.
2. Cards: You and the Dealer each get 2 private cards.
3. Board: 5 community cards are dealt in 3 stages:
   - Flop (3 cards) -> Turn (1 card) -> River (1 card)
4. Actions: On your turn, type 'fold', 'call', or 'raise' 
(regardless of capitalization or whitespace!)
5. Showdown: Best 5-card poker hand (using any mix of 
your 2 cards + the 5 board cards) wins the pot!
======================================================="""
    print(rules)

def runGameLoop():
# Runs the main game loop for the THP (Texas Hold'em Poker) game. It initializes the player and dealer, and manages the flow of the game.
    displayRules()
    # ---------------------------------------------------------
    # STEP 1: Initialize Player & Dealer Opponent
    # ---------------------------------------------------------
    startingChips = 1000
    
    # Create the human player and the AI dealer with equal starting stacks
    humanPlayer = Player("You", startingChips)
    dealerOpponent = Dealer("Dealer", startingChips)

    # ---------------------------------------------------------
    # STEP 2: Main Game Loop
    # ---------------------------------------------------------
    # Keep playing hands as long as BOTH participants still have chips > 0
    while humanPlayer.chips > 0 and dealerOpponent.chips > 0:
        
        print(f"\nCurrent Stacks -> You: {humanPlayer.chips} | Dealer: {dealerOpponent.chips}")
        
        # -----------------------------------------------------
        # STEP 3: Play One Hand Cycle
        # -----------------------------------------------------
        # The dealer runs the round between itself and the human player
        dealerOpponent.startHandCycle(humanPlayer)

    # ---------------------------------------------------------
    # STEP 4: Announce the Winner
    # ---------------------------------------------------------
    # Once the while loop breaks, check who still has chips left
    if humanPlayer.chips > 0:
        print(f"\nGAME OVER! You beat the Dealer and won all {humanPlayer.chips} chips!")
    else:
        print("\nGAME OVER! You ran out of chips. Dealer wins!")


if __name__ == "__main__":
    runGameLoop()