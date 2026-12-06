# Algorithm 1: Card Distribution (Bethel Hailegebriel)

import random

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

    # Algorithm 1A: Deck Refill (Bethel Hailegebriel)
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


# Test code
if __name__ == "__main__":

    # Creates 30 numbered cards
    cards = list(range(1, 31))

    # Adds 12 special cards
    cards.extend(["Steal"] * 4)
    cards.extend(["Shield"] * 4)
    cards.extend(["Swap"] * 4)

    # Creates an instance of the Deck class
    deck = Deck(cards)

    # Creates four players
    players = ["Player 1", "Player 2",
               "Player 3", "Player 4"]

    print("Starting deck:", len(deck))

    # Distributes five cards to each player
    hands = deck.distribute_card(players)

    print(hands)
    print("Cards remaining:", len(deck))

    # Tests drawing a new card
    new_card = deck.draw_card()

    if new_card is not None:
        hands["Player 1"]["hand"].append(new_card)

    print("Player 1 drew:", new_card)
    print("Updated Player 1 hand:", hands["Player 1"]["hand"])
    print("Cards remaining:", len(deck))


#-------------------------------------------------------------------------------


# Algorithm 2A: Steal and Shield System (Christian Lopez)
def steal_and_shield(attacking_player, target_player): 
    """
    Determines whether a player can successfully steal a card from another 
    player
    
    Primary Author: 
        Christian Lopez
        
    Techniques: 
        None 

    Args: 
        attacking_player (player): The player attempting to steal a card 
        target_player(player): The player being targeted and who may lose a card

    Returns: 
        Boolean: True if the steal is successful, False if it is blocked.

    Side Effects: 
        Removes the steal card from attacking players hand
        If the steal is successful, it transfers a card from the target player 
        to attacking player 
        If the target uses a shield card, it removes the shield card and 
        prevents a steal.
    """
    
    # Sequence of steps -- checks if attacking player has a card to steal
    steal_card = None 
    
    # Iteration
    for card in attacking_player.hand:
        
        # Conditional branching
        if card == "Steal":
            steal_card = card
            break
    
    # If steal card does not exist, stop the function
    if steal_card == None:
        return False
    
    # Useful result --> side effect (changing player hand)
    attacking_player.hand.remove(steal_card) 
    
    # Checks if player has shield
    shield_card = None 
    
    # Iteration
    for card in target_player.hand:
        
        # Conditional branching
        if card == "Shield":
            shield_card = card 
            break
        
        # If shield exists, then remove it and block steal
        # Conditional branching
    if shield_card != None: 
        target_player.hand.remove(shield_card)
        return False
        
        # Checks if target player has cards to steal
    if len(target_player.hand) == 0: 
        return False
        
         # Selects the first card in target players hand
    stolen_card = target_player.hand[0]
        
        # Transfers stolen card between players
        # Side effect (changes both players hands)
    target_player.hand.remove(stolen_card)
    attacking_player.hand.append(stolen_card)
    return True

# Test function. (A successful steal would look like this:)
# player 1 = mockplayer (["Steal", 3, 5])
# player 2 = mockplayer ([7, 9, 2])

# Result - steal_and_shield(player1, player2)
# Print ("successful steal:", result)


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


# Test function:
# final_scores = {
#     "Player 1": 20,
#     "Player 2": 20,
#     "Player 3": 12,
#     "Player 4": 25,
# }

# rankings = rank_players(final_scores)

# print("Player Rankings:")

# for player in rankings:
#     print(f"{player[0]}. {player[1]} - {player[2]} points")


#-------------------------------------------------------------------------------


# Algorithm 3: Swap System (Fischer Yigzaw)


#-------------------------------------------------------------------------------


# Algorithm 4: Turn Management and Game Ending (Sangeeth Mathew)