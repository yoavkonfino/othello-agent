from engine.board import (
    BOARD_SIZE, BLACK, WHITE,
    create_board, count_discs, get_legal_moves,
)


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


def test_black_first_moves():
    """Black has exactly 4 legal moves at the start."""
    board = create_board()
    mid = BOARD_SIZE // 2

    expected = [
        (mid - 2, mid - 1),   # above the top white disc
        (mid - 1, mid - 2),   # left of the top white disc
        (mid, mid + 1),       # right of the bottom white disc
        (mid + 1, mid),       # below the bottom white disc
    ]

    # sorted() puts both lists in the same order before we compare them
    assert sorted(get_legal_moves(board, BLACK)) == sorted(expected)
