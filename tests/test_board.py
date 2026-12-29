import pytest

from engine.board import (
    BOARD_SIZE, EMPTY, BLACK, WHITE, DRAW, PASS_ACTION,
    create_board, count_discs, get_legal_moves, play_move,
    get_legal_actions, play_action, is_game_over, get_winner,
)


def create_empty_board():
    """Return a board with no discs. The tests put their own discs on it."""
    return [[EMPTY] * BOARD_SIZE for row in range(BOARD_SIZE)]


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


def test_move_flips_discs():
    """A move flips the right discs and does not change the old board."""
    board = create_board()
    mid = BOARD_SIZE // 2

    new_board = play_move(board, mid - 1, mid - 2, BLACK)

    # Build the right answer by hand: the starting board with 2 changes
    expected = create_board()
    expected[mid - 1][mid - 2] = BLACK   # the new disc
    expected[mid - 1][mid - 1] = BLACK   # the white disc that flips

    assert new_board == expected

    # The old board must still be the starting board
    assert board == create_board()


def test_pass_is_refused_when_player_can_move():
    """Black has legal moves at the start, so Black is not allowed to pass."""
    board = create_board()

    assert PASS_ACTION not in get_legal_actions(board, BLACK)

    # The test passes only if this code gives a ValueError
    with pytest.raises(ValueError):
        play_action(board, PASS_ACTION, BLACK)


def test_pass_is_the_only_action_when_player_is_stuck():
    """White has no legal move here, so White must pass."""
    board = create_empty_board()
    board[0][0] = BLACK
    board[0][1] = WHITE

    assert get_legal_actions(board, WHITE) == [PASS_ACTION]

    # After the pass: the same discs, and it is Black's turn
    new_board, next_player = play_action(board, PASS_ACTION, WHITE)
    assert new_board == board
    assert next_player == BLACK


def test_game_is_not_over_when_someone_can_move():
    """The game continues if at least one player has a legal move."""
    # At the start both players can move
    assert not is_game_over(create_board())

    # Here White is stuck, but Black can still play
    board = create_empty_board()
    board[0][0] = BLACK
    board[0][1] = WHITE
    assert not is_game_over(board)


def test_black_wins():
    """Nobody can move, and Black has more discs."""
    last = BOARD_SIZE - 1
    board = create_empty_board()
    board[0][0] = BLACK
    board[0][1] = BLACK
    board[last][last] = WHITE

    assert is_game_over(board)
    assert get_winner(board) == BLACK


def test_white_wins():
    """Nobody can move, and White has more discs."""
    last = BOARD_SIZE - 1
    board = create_empty_board()
    board[0][0] = WHITE
    board[0][1] = WHITE
    board[last][last] = BLACK

    assert is_game_over(board)
    assert get_winner(board) == WHITE


def test_draw():
    """Nobody can move, and both players have the same number of discs."""
    last = BOARD_SIZE - 1
    board = create_empty_board()
    board[0][0] = BLACK
    board[last][last] = WHITE

    assert is_game_over(board)
    assert get_winner(board) == DRAW
