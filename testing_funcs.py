# def rank_players(final_scores):
#     """
#     Ranks players from highest score to lowest score.

#     Primary Author: 
#         Christian Lopez 
    
#     Techniques: 
#         Comprehension
#         Key function with sorted()

#     Args:
#         final_scores (dict): Dictionary containing each player's final score.

#     Returns:
#         list: Players ranked from highest score to lowest score.
#     """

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


# # Test function:
# # final_scores = {
# #     "Player 1": 20,
# #     "Player 2": 20,
# #     "Player 3": 12,
# #     "Player 4": 25,
# # }

# # rankings = rank_players(final_scores)

# # print("Player Rankings:")

# # for player in rankings:
# #     print(f"{player[0]}. {player[1]} - {player[2]} points")