BOARD_SIZE = 6   # the board is BOARD_SIZE x BOARD_SIZE

EMPTY = 0
BLACK = 1
WHITE = -1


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


if __name__ == "__main__":
    print_board(create_board())
