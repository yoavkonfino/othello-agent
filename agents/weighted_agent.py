# The weighted piece counter: every square has a fixed value
import random

from engine.board import (
    BOARD_SIZE, EMPTY, BLACK, WHITE,
    create_board, print_board, get_legal_actions, play_action, action_to_cell,
)

CORNER_VALUE = 20        # a corner can never be flipped
NEAR_CORNER_VALUE = -3   # touches a corner, so it can give the corner away
EDGE_VALUE = 3           # can be flipped only along the edge
MIDDLE_VALUE = 1         # all the other squares


def square_value(row, col):
    """Return the value of one square."""
    last = BOARD_SIZE - 1
    row_distance = min(row, last - row)   # steps to the closest top/bottom edge
    col_distance = min(col, last - col)   # steps to the closest left/right edge

    if row_distance == 0 and col_distance == 0:
        return CORNER_VALUE
    if row_distance <= 1 and col_distance <= 1:
        return NEAR_CORNER_VALUE
    if row_distance == 0 or col_distance == 0:
        return EDGE_VALUE
    return MIDDLE_VALUE


# The value of every square, in the same shape as the board
WEIGHTS = [[square_value(row, col) for col in range(BOARD_SIZE)]
           for row in range(BOARD_SIZE)]


def evaluate(board, player):
    """Return the score of the board for player. Higher is better."""
    score = 0
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            # board * player is 1 for my disc, -1 for the opponent's, 0 for empty
            score += WEIGHTS[row][col] * board[row][col] * player
    return score


class WeightedAgent:
    """A player that chooses the action with the best score after it."""

    name = "Weighted"

    def choose_action(self, board, player):
        """Return one legal action number for player."""
        best_score = None
        best_actions = []

        for action in get_legal_actions(board, player):
            new_board, next_player = play_action(board, action, player)
            score = evaluate(new_board, player)

            if best_score is None or score > best_score:
                best_score = score            # a new best score
                best_actions = [action]       # forget the old best actions
            elif score == best_score:
                best_actions.append(action)   # just as good, so keep both

        return random.choice(best_actions)


if __name__ == "__main__":
    print("Square values:")
    for row in WEIGHTS:
        print(" ".join(f"{value:3}" for value in row))

    board = create_board()
    print("Score at the start:", evaluate(board, BLACK))

    # Black can play in 2 places here: the corner (0, 0) or the middle (3, 3)
    test_board = [[EMPTY] * BOARD_SIZE for row in range(BOARD_SIZE)]
    test_board[0][1] = WHITE
    test_board[0][2] = BLACK
    test_board[3][1] = BLACK
    test_board[3][2] = WHITE
    print("Test board:")
    print_board(test_board)

    # Show the score of the board after every legal action
    for action in get_legal_actions(test_board, BLACK):
        new_board, next_player = play_action(test_board, action, BLACK)
        print("Cell", action_to_cell(action), "gives score", evaluate(new_board, BLACK))

    # The score for White is always the opposite of the score for Black
    assert evaluate(test_board, WHITE) == -evaluate(test_board, BLACK)

    agent = WeightedAgent()
    action = agent.choose_action(test_board, BLACK)
    print("The agent chose", action_to_cell(action))
