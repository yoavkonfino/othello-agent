BOARD_SIZE = 6   # the board is BOARD_SIZE x BOARD_SIZE

EMPTY = 0
BLACK = 1
WHITE = -1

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



if __name__ == "__main__":
    board = create_board()
    print("Start:")
    print_board(board)

    after_black = play_move(board, 2, 1, BLACK)
    print("Black plays (2, 1):")
    print_board(after_black)
    print("White can play:", get_legal_moves(after_black, WHITE))

    after_white = play_move(after_black, 1, 1, WHITE)
    print("White plays (1, 1):")
    print_board(after_white)

    print("The first board did not change:")
    print_board(board)
