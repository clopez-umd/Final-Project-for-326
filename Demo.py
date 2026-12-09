

















#                                     # DEMO




















# import random

# class Deck:

#     def __init__(self, cards):
#         self.cards = cards.copy()
#         self.discarded = []

#     def __len__(self):
#         return len(self.cards)

#     # Algorithm 1A: Deck Refill (Bethel Hailegebriel)
#     def refill_deck(self, required_cards):
        
#         # Checks if the deck already has enough cards
#         if len(self) >= required_cards:
#             return True

#         # Checks if there are enough cards to refill the deck
#         if len(self) + len(self.discarded) < required_cards:
#             return False

#         # Adds discarded cards back into the deck
#         self.cards.extend(self.discarded)

#         # Clears the discard pile
#         self.discarded.clear()

#         # Shuffles the deck
#         random.shuffle(self.cards)

#         return True

#     # Algorithm 1B: Card Distribution (Bethel Hailegebriel)
#     def distribute_card(self, players, cards_per_player=5):
       
#         # Checks if the requested number of cards is valid
#         if cards_per_player <= 0:
#             raise ValueError("Invalid number of cards")

#         # Calculates the total number of cards needed
#         required_cards = len(players) * cards_per_player

#         # Checks if there are enough cards available
#         if not self.refill_deck(required_cards):
#             raise ValueError("Not enough cards for players")

#         # Creates an empty dictionary for players' hands
#         player_hands = {}

#         # Goes through each player
#         for player in players:

#             # Creates an empty hand for each player
#             hand = []

#             # Randomly distributes cards to each player
#             for i in range(cards_per_player):

#                 # Randomly selects a card
#                 card = random.choice(self.cards)

#                 # Adds the card to the player's hand
#                 hand.append(card)

#                 # Removes the card from the deck
#                 self.cards.remove(card)

#             # Stores each player's hand in a dictionary
#             player_hands[player] = {"hand": hand}

#         return player_hands

#     def discard_card(self, card):
       
#         # Only special cards can be recycled
#         if card in ["Steal", "Shield", "Swap"]:
#             self.discarded.append(card)

#     def draw_card(self):
        
#         # Checks if a card is available
#         if not self.refill_deck(1):
#             return None

#         # Randomly selects a card
#         card = random.choice(self.cards)

#         # Removes the selected card from the deck
#         self.cards.remove(card)

#         return card

# #-------------------------------------------------------------------------------
# class Player:
#     def __init__(self, name, hand):
#         self.name = name
#         self.hand = hand
        
# # Algorithm 2A: Steal and Shield System (Christian Lopez)
# def steal_and_shield(attacking_player, target_player): 
    
#     # Sequence of steps -- checks if attacking player has a card to steal
#     steal_card = None 
    
#     # Iteration
#     for card in attacking_player.hand:
        
#         # Conditional branching
#         if card == "Steal":
#             steal_card = card
#             break
    
#     # If steal card does not exist, stop the function
#     if steal_card == None:
#         return False
    
#     # Useful result --> side effect (changing player hand)
#     attacking_player.hand.remove(steal_card) 
    
#     # Checks if player has shield
#     shield_card = None 
    
#     # Iteration
#     for card in target_player.hand:
        
#         # Conditional branching
#         if card == "Shield":
#             shield_card = card 
#             break
        
#         # If shield exists, then remove it and block steal
#         # Conditional branching
#     if shield_card != None: 
#         target_player.hand.remove(shield_card)
#         return False
        
#         # Checks if target player has cards to steal
#     if len(target_player.hand) == 0: 
#         return False
        
#          # Selects the first card in target players hand
#     stolen_card = target_player.hand[0]
        
#         # Transfers stolen card between players
#         # Side effect (changes both players hands)
#     target_player.hand.remove(stolen_card)
#     attacking_player.hand.append(stolen_card)
#     return True


# # Non-trivial algorithm 2B: Ranking Players Scores (Christian Lopez)  
# def rank_players(final_scores):

#     # Comprehension: This will create a list of player score pairs
#     player_scores = [(player, score) for player, score in
#                      final_scores.items()]

#     # Sorts players by their scores
#     ranked_players = sorted(player_scores, key=lambda player: player[1],
#                             reverse=True)

#     rankings = []
#     rank = 1 
#     previous_score = None
    
#     for player, score in ranked_players:
#         if previous_score is not None and score != previous_score:
#             rank = rank + 1
            
#         rankings.append((rank, player, score))
#         previous_score = score
            
#     return rankings


# #------------------------------------------------------------------------------


# # Algorithm 4: Turn Management and Game Ending (Sangeeth Mathew)
# def manage_turns(players, current_player, completed_rounds, final_scores):
# 	"""
# 	Manages player turns, tracks completed rounds, and determines when the 
#     game ends. 

# 	Args:
# 		players (list): List of players in the game.
# 		current_player (str): The player whose turn just finished.
# 		completed_rounds (int): Number of completed rounds.
# 		final_scores (dict): Total scores of all players.

# 	Returns:
# 		tuple: The next player and updated round count.
# 			   Returns None if the game ends for the next player.

# 	Side effects:
# 		Announces the next player, updates round progress, and announces the 
#     winner after 6 rounds.
# 	"""
# 	# Checks if there are players - Conditional branching
# 	if len(players) == 0:
# 		raise ValueError("There must be at least one player")

# 	# Finds the current player's position in the list
# 	current_index = players.index(current_player)

# 	# Moves to the next player
# 	next_index = current_index + 1

# 	# Checks if all players have finished their turns 
# 	# Conditional branching
# 	if completed_rounds >=6:

# 		# Finds the highest score
# 		highest_score = max(final_scores.values())

# 		# Creates a list of winners
# 		winners = []

# 		# Goes through each player - Iteration
# 		for player in players:

# 			# Checks if the player has the highest score
# 			if final_scores[player]== highest_score:
# 			    winners.append(player)
# 		# Announces the winner or a tie - Side effect
# 		if len(winners) == 1:
# 			print("Game Over!")
# 			print("Winner:", winners[0])
# 			print("Final Score:", highest_score)
# 		else:
# 			print("Game Over! It's a tie!")
# 			print("Winners:", winners)
# 			print("Final Score:", highest_score)

# 		# Returns None because the game has ended
# 		return None, completed_rounds

# 	# Determines who plays next
# 	next_player = players[next_index]

# 	# Announces the next player's turn - Side effect
# 	print("Next Turn:", next_player)
# 	print("Completed Rounds:", completed_rounds)

# 	# Returns updated turn information - Useful result
# 	return next_player, completed_rounds


# # Test code
# if __name__ == "__main__":

#     print("========= STEAL OR SWAP =========")

#     player_names = ["Christian", "Sangeeth", "Bethel", "Fischer"]

#     # Create the deck
#     cards = list(range(1, 31))
#     cards.extend(["Steal"] * 4)
#     cards.extend(["Shield"] * 4)
#     cards.extend(["Swap"] * 4)

#     deck = Deck(cards)

#     # Distribute cards (Bethel's algorithm)
#     hands = deck.distribute_card(player_names)

#     # Convert the dictionaries into Player objects
#     players = {}

#     for name in player_names:
#         players[name] = Player(name, hands[name]["hand"])

#     players["Christian"].hand[0] = "Steal"

#     print("\nCards have been distributed!")

#     for name in player_names:
#         print(name, ":", players[name].hand)

#     choice = input("\nChristian what do you want to do? ").lower()

#     if choice == "steal":

#         target_name = input(
#             "Who do you want to steal from? (Sangeeth, Bethel, Fischer): "
#         )

#         if target_name in players and target_name != "Christian":

#             result = steal_and_shield(
#                 players["Christian"],
#                 players[target_name]
#             )

#             if result:
#                 print("\nSuccessful steal!")
#             else:
#                 print("\nSteal unsuccessful. The target has a Shield.")

#             print("\nUpdated Hands:")

#             for name in player_names:
#                 print(name, ":", players[name].hand)

#         else:
#             print("Invalid target!")

#     else:
#         print("That action is not available yet.")
        
print("\n")
print ("Hello, World")