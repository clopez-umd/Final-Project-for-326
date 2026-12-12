# Algorithm 1A: Card Distribution (Bethel Hailegebriel)

import random

def load_cards():
    """
    Loads the cards from the cards.txt file
    
    Returns: 
        list: A list containing all the cards in the deck
    
    Side Effects: 
        Reads card data from cards.txt
        Converts numbered cards into integers.
    """
    cards = []

    with open("cards.txt", "r") as file:
        for line in file:
            card = line.strip()

            if card.isdigit():
                cards.append(int(card))
            else:
                cards.append(card)

    return cards

class Deck:
    """Manages the available cards and discard pile."""

    def __init__(self, cards):
        """
        Initializes the deck and discard pile.

        Primary Author:
            Bethel Hailegebriel

        Techniques:
            None

        Args:
            cards (list): List of available cards.
        """
        self.cards = cards.copy()
        self.discarded = []

    def __len__(self):
        """
        Returns the number of available cards.

        Primary Author:
            Bethel Hailegebriel

        Techniques:
            Magic methods other than __init__

        Returns:
            int: Number of remaining cards.
        """
        return len(self.cards)

    # Algorithm 1B: Deck Refill (Bethel Hailegebriel)
    def refill_deck(self, required_cards):
        """
        Refills the deck using discarded special cards
        when there aren't enough cards remaining.

        Primary Author:
            Bethel Hailegebriel

        Techniques:
            None

        Args:
            required_cards (int): Number of cards needed.

        Returns:
            bool: True if enough cards are available,
                False otherwise.

        Side Effects:
            Adds discarded cards back into the deck.
            Clears the discard pile.
            Shuffles the deck.
        """
        # Checks if the deck already has enough cards
        if len(self) >= required_cards:
            return True

        # Checks if there are enough cards to refill the deck
        if len(self) + len(self.discarded) < required_cards:
            return False

        # Adds discarded cards back into the deck
        self.cards.extend(self.discarded)

        # Clears the discard pile
        self.discarded.clear()

        # Shuffles the deck
        random.shuffle(self.cards)

        return True

    # Algorithm 1B: Card Distribution (Bethel Hailegebriel)
    def distribute_card(self, players, cards_per_player=5):
        """
        Randomly distributes cards to each player.

        Primary Author:
            Bethel Hailegebriel

        Techniques:
            Optional parameters and/or keyword arguments

        Args:
            players (list): List of player names.
            cards_per_player (int): Number of cards given
                to each player. Defaults to 5.

        Returns:
            dict: Each player's name and hand of cards.

        Side Effects:
            Removes distributed cards from the deck.
            Refills the deck when necessary.

        Raises:
            ValueError: If there are not enough cards
                or the requested amount is invalid.
        """
        # Checks if the requested number of cards is valid
        if cards_per_player <= 0:
            raise ValueError("Invalid number of cards")

        # Calculates the total number of cards needed
        required_cards = len(players) * cards_per_player

        # Checks if there are enough cards available
        if not self.refill_deck(required_cards):
            raise ValueError("Not enough cards for players")

        # Creates an empty dictionary for players' hands
        player_hands = {}

        # Goes through each player
        for player in players:

            # Creates an empty hand for each player
            hand = []

            # Randomly distributes cards to each player
            for i in range(cards_per_player):

                # Randomly selects a card
                card = random.choice(self.cards)

                # Adds the card to the player's hand
                hand.append(card)

                # Removes the card from the deck
                self.cards.remove(card)

            # Stores each player's hand in a dictionary
            player_hands[player] = {"hand": hand}

        return player_hands

    def discard_card(self, card):
        """
        Adds a used special card to the discard pile.

        Primary Author:
            Bethel Hailegebriel

        Techniques:
            None

        Args:
            card (str): Special card being discarded.

        Side Effects:
            Updates the discard pile.
        """
        # Only special cards can be recycled
        if card in ["Steal", "Shield", "Swap"]:
            self.discarded.append(card)

    def draw_card(self):
        """
        Randomly draws one card from the deck.

        Primary Author:
            Bethel Hailegebriel

        Techniques:
            None

        Returns:
            int or str: The card drawn from the deck.
            None: If there are no cards available.

        Side Effects:
            Removes the selected card from the deck.
            Refills the deck when necessary.
        """
        # Checks if a card is available
        if not self.refill_deck(1):
            return None

        # Randomly selects a card
        card = random.choice(self.cards)

        # Removes the selected card from the deck
        self.cards.remove(card)

        return card



#-------------------------------------------------------------------------------


# Algorithm 2A: Steal and Shield System (Christian Lopez)
def steal_and_shield(attacking_player, target_player, deck=None): 
    """
    Determines whether a player can successfully steal a card from another 
    player
    
    Primary Author: 
        Christian Lopez
        
    Techniques: 
       None

    Args: 
        attacking_player (dict): Dictionary containing the attacking players
            hand
        target_player(dict): Dictionary containing the target players hand
        deck (Deck): Deck object that will discard steal and shield cards

    Returns: 
        int or str or bool: The stolen card if the steal succeeds, or False if 
            the steal cannot be performed or is blocked

    Side Effects: 
        Removes the steal card from attacking players hand
        Removes the shield card from the target players hand if the steal is
            blocked
        Transfers a randomly selected card from the target players hand to the
            attacking players hand if the steal succeeds.
        Adds used steal and shield cards to the discard pile when a deck object 
            is provided
    """
    
    # Checks if attacking player has a steal card
    if "Steal" not in attacking_player["hand"]:
        return False
    
    # Checks if target player has cards
    if len(target_player["hand"]) == 0: 
        return False
    
    # Removes the steal card from attacking players hand
    attacking_player["hand"].remove("Steal")
    
    # Adds the used steal card to the discard pile
    if deck is not None:
        deck.discard_card("Steal")
    
    # Checks if target player has a shield card
    has_shield = False
    for card in target_player["hand"]:
        if card == "Shield":
            has_shield = True
            break
    
     # Removes the shield card
    if has_shield:
        target_player["hand"].remove("Shield")
        # Adds the shield to the discard pile
        if deck is not None:
            deck.discard_card("Shield")
            
        print ("Shield blocked the steal!")
        return False
    
    # Randomly selects a card from target players hand
    stolen_card = random.choice(target_player["hand"])
    # Removes the card from target players hand
    target_player["hand"].remove(stolen_card)
    # Adds stolen card to attacking players hand
    attacking_player["hand"].append(stolen_card)
    
    return stolen_card
        

# Non-trivial algorithm 2B: Ranking Players Scores (Christian Lopez)  
def rank_players(final_scores):
    """
    Ranks players from highest score to lowest score.

    Primary Author: 
        Christian Lopez 
    
    Techniques: 
        Comprehension
        Key function with sorted()

    Args:
        final_scores (dict): Dictionary containing each player's final score.

    Returns:
        list: Players ranked from highest score to lowest score.
        
    Side Effects: 
        None
    """

    # Comprehension: This will create a list of player score pairs
    player_scores = [(player, score) for player, score in
                     final_scores.items()]
    # Sorts players by their scores
    ranked_players = sorted(player_scores, key=lambda player: player[1],
                            reverse=True)

    rankings = []
    rank = 1 
    previous_score = None
    
    for player, score in ranked_players:
        if previous_score is not None and score != previous_score:
            rank = rank + 1
            
        rankings.append((rank, player, score))
        previous_score = score
            
    return rankings

#-------------------------------------------------------------------------------

# Algorithm 3A: Swap System (Fischer Yigzaw)
def swap_cards(player1, player2, deck):
    """
    Swaps one random card between the two players.
    
    Primary Author:
        Fischer Yigzaw
    
    Techniques: 
        None 
    
    Args: 
        player1 (dict): The player using the swap card.
        player2 (dict): The player that is being targeted.
        deck (Deck): The deck with the discard pile.
    
    Returns: 
        None: Both players' hands are to be updated directly.
    
    Side Effects: 
        Removes the Swap card from player1's hand.
        Adds the used Swap card to the discard pile. 
        Replaces one random card between both the players. 
    
    Raises: 
        ValueError: If a player swaps with themsevles, and don't have a
        SWAP card, or either has no cards avaiable to replace. 
    
    Iteration:
        Uses a for loop to check each of the cards in player1's hand for SWAP.
    """
    # Checks if both of the players are the same (Conditional branching)
    if player1 is player2:
        raise ValueError("Players cannot swap with themselves")
    # Checks each cards in player1's hand for Swap
    swap_card = None
    for card in player1["hand"]:
        if card == "Swap":
            swap_card = card
            break
    
    # Checks if player1 has a Swap card
    if swap_card is None:
        raise ValueError("Player 1 does not have a Swap card")
    if len(player1["hand"]) < 2 or len(player2["hand"]) == 0:
        raise ValueError("Both players need a card to exchange")
    
    # Removes the used Swap card (Side effect)
    
    player1["hand"].remove(swap_card)
    deck.discard_card(swap_card)
    
    # Randomly selects one card for each player's hand
    
    card1 = random.choice(player1["hand"])
    card2 = random.choice(player2["hand"])
    
    # Exchanges the cards and updates players' hands (Side effect)
    player1["hand"].remove(card1)
    player2["hand"].remove(card2)
    player1["hand"].append(card2)
    player2["hand"].append(card1)
    

# Algorithm 3B: Swap Result Summary (Fischer Yigzaw)
def swap_summary(player1, player2, deck, player1_name, player2_name):
    """
    Does the Swap and calculates the change in points from both players' hands.  
    
    Primary Author:
        Fischer Yigzaw
    
    Techniques: 
        F-strings containing expressions
        Sequence unpacking 
    
    Args: 
        player1 (dict): The player using the swap card.
        player2 (dict): The player that is being targeted.
        deck (Deck): The deck with the discard pile.
    
    Returns: 
        str: A summary of the change in points for both players (+ or - points).
    
    Side Effects: 
        Updates both players' hands.
        Updates discard pile by calling the swap_cards functions. 
    
    Raises: 
        ValueError: If a player swaps with themsevles, and don't have a
        Swap card, or either has no cards avaiable to replace. 
    
    Iteration:
        Uses a for loop to check each of the cards in players' hand and 
        calculate their points before and after the swap.
    """
    # Calculates both players' points before the swap 
    before_swap_points = []
    
    for player in (player1, player2):
        total = 0 
        for card in player["hand"]:
            if isinstance(card, int):
                total += card
        before_swap_points.append(total)
    
    # Performs that swap using Algorithm 3A
    swap_cards(player1, player2, deck)
    
    # Calculates both players' points after swap
    
    after_swap_points = []
    
    for player in (player1, player2):
        total = 0 
        for card in player["hand"]:
            if isinstance(card, int):
                total += card
        after_swap_points.append(total)
    
    # Assigns each player's points (Sequence unpacking)
    before1, before2 = before_swap_points
    after1, after2 = after_swap_points
    
    # Calculates the change in points - positive or negative points
    # (F-strings containing expressions)
    summary = (
        f"{player1_name.title()} point change: {after1 - before1}\n"
        f"{player2_name.title()} point change: {after2 - before2}"
    )
    return summary
    
#-------------------------------------------------------------------------------

# Algorithm 4A: Turn Management (Sangeeth Mathew)
def manage_turns(players, current_player, completed_rounds, final_scores):
    """
    Advances to the next player and tracks completed rounds.

    Primary Author:
        Sangeeth Mathew

    Techniques:
        Conditional expressions

    Args:
        players (list): Player names in turn order.
        current_player (int): Index of the player who just finished a turn.
        completed_rounds (int): Number of rounds already completed.
        final_scores (dict): Total points.

    Returns:
        tuple: The next player index and the updated round count.

    Side Effects:
        Announces the final results after six completed rounds.
    """
    # Checks whether the last player has finished their turn
    next_player = current_player + 1
    round_finished = next_player == len(players)

    # Returns to the first player when a new round begins
    next_player = 0 if round_finished else next_player

    # Counts the round and announces results after the sixth round
    if round_finished:
        completed_rounds += 1
        if completed_rounds == 6:
            announce_results(final_scores)

    return next_player, completed_rounds


# Algorithm 4B: Final Results (Sangeeth Mathew)
def announce_results(final_scores):
    """
    Displays the final rankings and announces the winner or tie.

    Primary Author:
        Sangeeth Mathew

    Techniques:
        None

    Args:
        final_scores (dict): Each player's total points.

    Side Effects:
        Prints the final rankings and the names of all first-place players.
    """
    rankings = rank_players(final_scores)
    winners = []

    # Displays the standings and collects each first-place player
    print("\nFinal rankings:")
    for result in rankings:
        rank = result[0]
        player = result[1]
        score = result[2]
        print(rank, "-", player, "-", score, "points")

        if rank == 1:
            winners.append(player)

    # Announces a single winner or lists everyone tied for first
    if len(winners) == 1:
        print("\nWinner:", winners[0])
    else:
        print("Tie between:", ", ".join(winners))


# Algorithm 4C: Turn Action Selection (Sangeeth Mathew)
def choose_turn_action(hand, opponent_hands):
    """
    Determines which actions are legal and asks the player to choose one.

    Primary Author:
        Sangeeth Mathew

    Techniques:
        Set operations (intersection)

    Args:
        hand (list): Cards in the current player's hand.
        opponent_hands (list): Hands belonging to the other players.

    Returns:
        str: "steal", "swap", or "skip" if no action is available.

    Side Effects:
        Prompts the player until they enter a legal action.
    """
    # Checks which special actions have an eligible opponent
    special_actions = set()
    if any(opponent_hands):
        special_actions.add("Steal")
        if len(hand) >= 2:
            special_actions.add("Swap")

    # Keeps only special actions the player has a card for
    legal_actions = set(hand) & special_actions

    # Skips the action when the player cannot make a legal move
    if not legal_actions:
        return "skip"

    # Prompts the player until they select an action from the menu
    while True:
        print("Available actions:", legal_actions)
        action = input("Choose an action: ").strip().title()
            
        if action in legal_actions:
            return action.lower()
            
        print("Choose one of the listed actions.")
        
#-------------------------------------------------------------------------------

# Game Program

if __name__ == "__main__":

    cards = load_cards()
        
    random.shuffle(cards) # --> shuffles cards
    deck = Deck(cards) # --> creates deck
    players = ["player 1", "player 2", "player 3", "player 4"] # creates players
    
    player_hands = deck.distribute_card(players)
    
    print("\n================================")
    print("       WELCOME TO STEAL OR SWAP")
    print("================================")
    
    # Lets start the game now! 
    current_player_index = 0
    completed_rounds = 0 
    
    while completed_rounds < 6: # --> while loop so it wont finish until it
                                # it reaches round 6
        
        # Gets current player name and hand
        current_player = players[current_player_index]
        current_hand = player_hands[current_player]["hand"]
        
        print("\n")
        print("=" * 45)
        print(f"ROUND {completed_rounds + 1} - {current_player.upper()}")
        print("=" * 45)

        print(f"\nYour hand: {current_hand}")
        
        # Calculates current player points
        current_points = 0 
        for card in current_hand:
            if isinstance(card, int):
                current_points += card
        
        print(f"Points: {current_points}")
        print("\n")
        
        # Collects other players hands
        opponent_hands = []
        
        for name in players:
            if name != current_player:
                opponent_hands.append(player_hands[name]["hand"])
        
        # Tells other player to choose an action
        action = choose_turn_action(current_hand, opponent_hands)
        
        # Steal action
        if action == "steal":
            available_targets = []
            
            for name in players:
                if name != current_player:
                    if len(player_hands[name]["hand"]) > 0:
                        available_targets.append(name)
            
            print("\n")
            print("-" * 40)
            print("PLAYERS YOU CAN STEAL FROM")
            print("-" * 40)

            for name in available_targets:
                print("-", name)

            print()
            
            target_name = input("Enter players name: ").strip().lower()
            
            # Avoiding human error:
            while target_name not in available_targets:
                print("\nPlease choose a valid player.")
                target_name = input ("Enter the players name: ").strip().lower()
            
            print("\n")
            # Lets get some steals and shields! 
            stolen_card = steal_and_shield(player_hands[current_player], 
                                            player_hands[target_name], deck)
            
            if stolen_card:
                if isinstance(stolen_card, int): 
                    print(current_player, "stole a", stolen_card, 
                          "point card from", target_name)
                else: 
                    print(current_player, "stole a", stolen_card, "card from", 
                          target_name)
            else:
                print("\n")
            
        # Lets get some swaps into the game!
        elif action == "swap":
            available_targets = []
            
            for name in players:
                if name != current_player:
                    if len(player_hands[name]["hand"]) > 0:
                        available_targets.append(name)
            print()
            print("Players you can swap with:", ", ".join(available_targets))
            
            print()
            target_name = input("Enter the players name: ").strip().lower()
            
            # Avoiding human error
            while target_name not in available_targets:
                print("Please choose a valid player.")
                target_name = input("Enter the players name: ").strip().lower()
            
            # Swap function 
            summary = swap_summary(player_hands[current_player], 
                                   player_hands[target_name], 
                                   deck, current_player, 
                                   target_name)
            
            print()
            print("Swap successful!")
            print(summary)
            
        # Optional skip
        else: 
            print(current_player, "has no available action.")
            print(f"{current_player} skipped")
        
        # Draws a new card after action 
        new_card = deck.draw_card()
        
        if new_card is not None:
            current_hand.append(new_card)
            print(current_player, "drew a new card:", new_card)
        else: 
            print("No cards are available to draw")
        
        # Calculating points for all players: 
        final_scores = {}
        
        for name in players:
            total_points = 0 
            for card in player_hands[name]["hand"]:
                if isinstance(card, int):
                    total_points += card
            final_scores[name] = total_points
            
        # Standings: 
        print("\nCurrent standings:")
        
        for name in players: 
            print(name, "-", final_scores[name], "points")
        
        # Turn management: 
        current_player_index, completed_rounds = manage_turns(players, 
                                                        current_player_index,
                                                              completed_rounds,
                                                              final_scores
                                                              )
         