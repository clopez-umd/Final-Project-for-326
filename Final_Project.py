# Algorithm 1: Card Distribution (Bethel Hailegebriel)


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

    # Resultt - steal_and_shield(player1, player2)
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