# The random agent: it picks any legal action
import random

from engine.board import (
    BOARD_SIZE, EMPTY, BLACK, WHITE, PASS_ACTION,
    create_board, print_board, get_legal_actions, action_to_cell,
)


class RandomAgent:
    """A player that chooses a random legal action."""

    name = "Random"

    def choose_action(self, board, player):
        """Return one legal action number for player."""
        actions = get_legal_actions(board, player)
        return random.choice(actions)


if __name__ == "__main__":
    agent = RandomAgent()
    board = create_board()
    print_board(board)

    # Ask for an action 5 times on the same board
    for i in range(5):
        action = agent.choose_action(board, BLACK)
        print("The agent chose action", action, "- cell", action_to_cell(action))

    # Check many times that the agent never chooses an illegal action
    for i in range(1000):
        assert agent.choose_action(board, BLACK) in get_legal_actions(board, BLACK)
    print("1000 choices, all legal")

    # White has no legal move on this board, so the agent must pass
    stuck_board = [[EMPTY] * BOARD_SIZE for row in range(BOARD_SIZE)]
    stuck_board[0][0] = BLACK
    stuck_board[0][1] = WHITE
    action = agent.choose_action(stuck_board, WHITE)
    print("White is stuck, so the agent passes:", action == PASS_ACTION)
