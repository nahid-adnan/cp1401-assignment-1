"""

CP1401 2026 TR1 Assignment 1
Program 2 – Tennis Result
Name: B M NAHID HASAN
Date started: 04/03/2026

Pseudocode:

FAST_MATCH_MIN_LIMIT = 8
print "Welcome Player 1. How was your match?"

get player_1_score
get opponent_1_score

if player_1_score > opponent_1_score
    print "You won! :)"
else if player_1_score < opponent_1_score
    print "You lost :( Keep trying."
else
    print "It's a draw."

total_game_score = player_1_score + opponent_1_score
if total_game_score >= FAST_MATCH_MIN_LIMIT
    print "Congratulations on playing a fast match!"


Explanation: I used an 'if-elif-else' structure for the match result because the three outcomes win, loss, and draw are
mutually exclusive. I used a different 'if' statement for the fast match condition as it is an independent condition that
can happen without depending on the match results.


"""


# Minimum limit for fast match

FAST_MATCH_MIN_LIMIT = 8
print("Welcome Player 1. How was your match?")

# scores of player and opponent

player_1_score = int(input("   Your score: "))
opponent_1_score = int(input("Opponent score: "))

# outcomes on the basis of scores count

if player_1_score > opponent_1_score:
    print("You won! :)")
elif player_1_score < opponent_1_score:
    print("You lost :( Keep trying.")
else:
    print("It's a draw.")

# Fast Match Condition Check

total_game_score = player_1_score + opponent_1_score
if total_game_score >= FAST_MATCH_MIN_LIMIT:
    print("Congratulations on playing a fast match!")










