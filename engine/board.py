import random

BOARD_SIZE = 6   # the board is BOARD_SIZE x BOARD_SIZE

EMPTY = 0
BLACK = 1
WHITE = -1
DRAW = 0         # used only as a game result: nobody won

PASS_ACTION = BOARD_SIZE * BOARD_SIZE   # the first number after all the cells
NUM_ACTIONS = PASS_ACTION + 1           # all the cells, plus pass

# The 8 directions, written as (row step, column step)
DIRECTIONS = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1),          ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1),
]


def create_board():
    """Return the starting board: 4 discs in the middle."""
    board = []
    for row in range(BOARD_SIZE):
        board.append([EMPTY] * BOARD_SIZE)   # a new list for every row

    mid = BOARD_SIZE // 2
    board[mid - 1][mid - 1] = WHITE
    board[mid][mid] = WHITE
    board[mid - 1][mid] = BLACK
    board[mid][mid - 1] = BLACK
    return board


def print_board(board):
    """Print the board. B = black, W = white, . = empty."""
    symbols = {EMPTY: ".", BLACK: "B", WHITE: "W"}

    print("  " + " ".join(str(col) for col in range(BOARD_SIZE)))
    for row in range(BOARD_SIZE):
        print(str(row) + " " + " ".join(symbols[cell] for cell in board[row]))


def is_on_board(row, col):
    """Return True if (row, col) is a real cell on the board."""
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE


def flips_in_direction(board, row, col, player, d_row, d_col):
    """Return the discs that flip in ONE direction if player plays at (row, col)."""
    flips = []
    r = row + d_row          # take the first step away from the new disc
    c = col + d_col

    # Keep walking while we see opponent discs, and remember them
    while is_on_board(r, c) and board[r][c] == -player:
        flips.append((r, c))
        r += d_row
        c += d_col

    # We stopped. Is there one of our own discs at the end?
    if is_on_board(r, c) and board[r][c] == player:
        return flips
    return []


def get_flips(board, row, col, player):
    """Return ALL discs that flip if player plays at (row, col)."""
    if board[row][col] != EMPTY:
        return []            # the cell is taken, so nothing can flip

    all_flips = []
    for d_row, d_col in DIRECTIONS:
        all_flips += flips_in_direction(board, row, col, player, d_row, d_col)
    return all_flips


def get_legal_moves(board, player):
    """Return a list of all cells (row, col) where player can play."""
    moves = []
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if len(get_flips(board, row, col, player)) > 0:
                moves.append((row, col))
    return moves


def play_move(board, row, col, player):
    """Return a NEW board after player plays at (row, col)."""
    flips = get_flips(board, row, col, player)
    if len(flips) == 0:
        raise ValueError(f"Illegal move: ({row}, {col})")

    new_board = [line[:] for line in board]   # copy every row
    new_board[row][col] = player              # put the new disc
    for r, c in flips:
        new_board[r][c] = player              # flip the trapped discs
    return new_board


def cell_to_action(row, col):
    """Turn a cell (row, col) into one action number."""
    return row * BOARD_SIZE + col


def action_to_cell(action):
    """Turn an action number back into a cell (row, col)."""
    if not 0 <= action < PASS_ACTION:
        raise ValueError(f"Action {action} is not a cell")
    row = action // BOARD_SIZE    # how many full rows come before this cell
    col = action % BOARD_SIZE     # how many steps into the row
    return row, col


def get_legal_actions(board, player):
    """Return a list of all action numbers that player is allowed to play."""
    actions = []
    for row, col in get_legal_moves(board, player):
        actions.append(cell_to_action(row, col))

    if len(actions) == 0:
        actions.append(PASS_ACTION)   # no legal move, so pass is the only choice
    return actions


def play_action(board, action, player):
    """Play any action, including pass. Return (new board, next player)."""
    if action not in get_legal_actions(board, player):
        raise ValueError(f"Illegal action: {action}")

    if action == PASS_ACTION:
        new_board = [line[:] for line in board]   # same discs, nothing changes
    else:
        row, col = action_to_cell(action)
        new_board = play_move(board, row, col, player)

    return new_board, -player                     # now it is the opponent's turn


def is_game_over(board):
    """Return True if neither player has a legal move."""
    black_moves = get_legal_moves(board, BLACK)
    white_moves = get_legal_moves(board, WHITE)
    return len(black_moves) == 0 and len(white_moves) == 0


def count_discs(board):
    """Return (number of black discs, number of white discs)."""
    black = 0
    white = 0
    for row in board:
        black += row.count(BLACK)
        white += row.count(WHITE)
    return black, white


def get_winner(board):
    """Return BLACK, WHITE or DRAW. Use it only when the game is over."""
    black, white = count_discs(board)
    if black > white:
        return BLACK
    if white > black:
        return WHITE
    return DRAW


def play_random_game():
    """Play one full game with random actions. Return the final board."""
    names = {BLACK: "Black", WHITE: "White"}
    board = create_board()
    player = BLACK                     # Black always starts
    turn = 1

    while not is_game_over(board):
        action = random.choice(get_legal_actions(board, player))

        if action == PASS_ACTION:
            print(turn, names[player], "passes")
        else:
            print(turn, names[player], "plays", action_to_cell(action))

        board, player = play_action(board, action, player)
        turn += 1

    return board


if __name__ == "__main__":
    board = create_board()
    print("Start:")
    print_board(board)

    mid = BOARD_SIZE // 2    # so the test moves fit any board size
    after_black = play_move(board, mid - 1, mid - 2, BLACK)
    print("Black plays", (mid - 1, mid - 2))
    print_board(after_black)
    print("White can play:", get_legal_moves(after_black, WHITE))

    after_white = play_move(after_black, mid - 2, mid - 2, WHITE)
    print("White plays", (mid - 2, mid - 2))
    print_board(after_white)

    print("The first board did not change:")
    print_board(board)

    print("Number of actions:", NUM_ACTIONS, "- pass is action", PASS_ACTION)
    print("Cell (2, 1) is action", cell_to_action(2, 1))
    print("Cell (1, 2) is action", cell_to_action(1, 2))

    # Turn every cell into an action and back. We must get the same cell.
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            assert action_to_cell(cell_to_action(row, col)) == (row, col)
    print("All cells turn into actions and back correctly")

    print("Black's legal actions at the start:", get_legal_actions(board, BLACK))

    # A small test board: one black disc and one white disc in the top row
    pass_board = []
    for row in range(BOARD_SIZE):
        pass_board.append([EMPTY] * BOARD_SIZE)
    pass_board[0][0] = BLACK
    pass_board[0][1] = WHITE

    print("Test board:")
    print_board(pass_board)
    print("Black's legal actions:", get_legal_actions(pass_board, BLACK))
    print("White's legal actions:", get_legal_actions(pass_board, WHITE))

    # White passes: the discs stay the same and the turn goes to Black
    new_board, next_player = play_action(pass_board, PASS_ACTION, WHITE)
    print("White passes. Same discs:", new_board == pass_board)
    print("Next player is Black:", next_player == BLACK)

    # Black plays a normal action: the turn goes to White
    new_board, next_player = play_action(pass_board, cell_to_action(0, 2), BLACK)
    print("Black plays (0, 2):")
    print_board(new_board)
    print("Next player is White:", next_player == WHITE)

    # Black has legal moves at the start, so pass must give an error
    try:
        play_action(board, PASS_ACTION, BLACK)
        print("PROBLEM: this pass should not be allowed")
    except ValueError as error:
        print("Pass was refused:", error)

    # The game is not over at the start, and not over when only White is stuck
    print("Start, game over:", is_game_over(board))
    print("Test board, game over:", is_game_over(pass_board))

    # Black played (0, 2) on the test board, so White has no discs left
    print("After Black plays (0, 2), game over:", is_game_over(new_board))
    print("Discs (black, white):", count_discs(new_board))
    print("Black won:", get_winner(new_board) == BLACK)

    # One disc each, in opposite corners: nobody can move, and it is a draw
    last = BOARD_SIZE - 1
    draw_board = []
    for row in range(BOARD_SIZE):
        draw_board.append([EMPTY] * BOARD_SIZE)
    draw_board[0][0] = BLACK
    draw_board[last][last] = WHITE
    print("Draw board, game over:", is_game_over(draw_board))
    print("Draw:", get_winner(draw_board) == DRAW)

    # One full random game, from start to end
    print("Random game:")
    final_board = play_random_game()
    print("Final board:")
    print_board(final_board)

    black, white = count_discs(final_board)
    print("Black discs:", black, "- White discs:", white)

    winner = get_winner(final_board)
    if winner == BLACK:
        print("Black wins")
    elif winner == WHITE:
        print("White wins")
    else:
        print("It is a draw")
