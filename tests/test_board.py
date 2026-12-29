from engine.board import BOARD_SIZE, BLACK, WHITE, create_board, count_discs


def test_starting_board():
    """The starting board has 4 discs in the right places."""
    board = create_board()
    mid = BOARD_SIZE // 2

    # The 4 middle cells
    assert board[mid - 1][mid - 1] == WHITE
    assert board[mid][mid] == WHITE
    assert board[mid - 1][mid] == BLACK
    assert board[mid][mid - 1] == BLACK

    # Only 2 black discs and 2 white discs, so all other cells are empty
    assert count_discs(board) == (2, 2)
