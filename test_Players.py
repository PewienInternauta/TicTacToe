from classes import TileState, TicTacToe, TerminalInterface, AI
from errors import (
    InvalidBoardError,
    InvalidNameError,
    InvalidDifficultyError,
    TileIndexError
    )
import pytest


def test_TerimanlInterface_default():
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player._board == board
    assert player.name == "Player"


def test_TerminalInterface_invalid_board():
    board = TileState()
    with pytest.raises(InvalidBoardError):
        TerminalInterface(board)


def test_TerminalInterface_invalid_name():
    board = TicTacToe()
    with pytest.raises(InvalidNameError):
        TerminalInterface(board, 28)


def test_TerminalInterface_name():
    board = TicTacToe()
    player = TerminalInterface(board, "Kazik")
    assert player.name == "Kazik"


def test_TerminalInterface_getTile_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player._getTile(board) == 2


def test_TerminalInterface_getTile_exit(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "exit")
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player._getTile(board) is None
    assert player.exit is True


def test_TerminalInterface_getTile_invalid_segment(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    board = TicTacToe()
    player = TerminalInterface(board)
    with pytest.raises(InvalidBoardError):
        player._getTile(4)


def test_TerminalInterface_chooseMove_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    monkeypatch.setattr("classes.TerminalInterface._drawBoard", lambda _: _)
    board = TicTacToe(nest=True)
    player = TerminalInterface(board)
    assert player.chooseMove() == [2, 2]


def test_TerminalInterface_chooseMove_force(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    monkeypatch.setattr("classes.TerminalInterface._drawBoard", lambda _: _)
    board = TicTacToe(nest=True)
    player = TerminalInterface(board)
    assert player.chooseMove(5) == [5, 2]


def test_TerminalInterface_chooseMove_force_invalid_value(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    monkeypatch.setattr("classes.TerminalInterface._drawBoard", lambda _: _)
    board = TicTacToe(nest=True)
    player = TerminalInterface(board)
    with pytest.raises(TileIndexError):
        player.chooseMove(-5)


def test_TerminalInterface_chooseMove_force_invalid_type(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    monkeypatch.setattr("classes.TerminalInterface._drawBoard", lambda _: _)
    board = TicTacToe(nest=True)
    player = TerminalInterface(board)
    with pytest.raises(TileIndexError):
        player.chooseMove("-5")


def test_AI_default():
    board = TicTacToe()
    ai = AI(board)
    assert ai._board == board
    assert ai._difficulty == 0


def test_AI_easy():
    board = TicTacToe()
    ai = AI(board, difficulty=0)
    assert ai._board == board
    assert ai._difficulty == 0


def test_AI_board_wrong_type():
    board = TileState()
    with pytest.raises(InvalidBoardError):
        AI(board)


def test_AI_difficulty_invalid_type():
    board = TicTacToe()
    with pytest.raises(InvalidDifficultyError):
        AI(board, difficulty="d")


def test_AI_difficulty_invalid():
    board = TicTacToe()
    with pytest.raises(InvalidDifficultyError):
        AI(board, difficulty=6)


def test_AI_difficulty_invalid_negative():
    board = TicTacToe()
    with pytest.raises(InvalidDifficultyError):
        AI(board, difficulty=-6)


def test_AI_randomMove():
    board = TicTacToe(nest=True)
    ai = AI(board)
    move = ai._randomMove()
    assert board.tiles[move[0]] in board.moves
    assert board.tiles[move[0]].tiles[move[1]] in board.tiles[move[0]].moves


def test_AI_winningMoves_horizontal():
    board = TicTacToe()
    ai = AI(board)
    for index in range(2):
        board.setState(True, [index])
    assert ai._winningMoves(board, True) == [2]
    assert ai._winningMoves(board, False) == []


def test_AI_winningMoves_vertical():
    board = TicTacToe()
    ai = AI(board)
    for index in range(2):
        board.setState(True, [index*3+3])
    assert ai._winningMoves(board, True) == [0]
    assert ai._winningMoves(board, False) == []


def test_AI_winningMoves_diagonal():
    board = TicTacToe()
    ai = AI(board)
    for index in range(2):
        board.setState(False, [index*4])
    assert ai._winningMoves(board, True) == []
    assert ai._winningMoves(board, False) == [8]


def test_AI_winningMoves_center():
    board = TicTacToe()
    ai = AI(board)
    board.setState(True, [3])
    board.setState(True, [5])
    assert ai._winningMoves(board, True) == [4]
    assert ai._winningMoves(board, False) == []


def test_AI_winningMoves_multiple():
    board = TicTacToe()
    ai = AI(board)
    board.setState(True, [0])
    board.setState(True, [3])
    board.setState(True, [5])
    assert ai._winningMoves(board, True) == [4, 6]
    assert ai._winningMoves(board, False) == []


def test_AI_winningMoves_multiple_double():
    board = TicTacToe()
    ai = AI(board)
    board.setState(True, [0])
    board.setState(True, [3])
    board.setState(True, [5])
    board.setState(False, [7])
    board.setState(False, [8])
    assert ai._winningMoves(board, True) == [4, 6]
    assert ai._winningMoves(board, False) == [6]


def test_AI_bestMove_simple():
    board = TicTacToe(nest=True)
    ai = AI(board)
    board.setState(False, [0, 0])
    board.setState(False, [0, 1])
    assert ai._bestMove() == [0, 2]


def test_AI_bestMove_simple_block():
    board = TicTacToe(nest=True)
    ai = AI(board)
    board.setState(True, [0, 0])
    board.setState(True, [0, 1])
    assert ai._bestMove() == [0, 2]


def test_AI_bestMove_simple_win_over_block():
    board = TicTacToe(nest=True)
    ai = AI(board)
    board.setState(True, [0, 0])
    board.setState(True, [0, 1])
    board.setState(False, [1, 0])
    board.setState(False, [1, 1])
    assert ai._bestMove() == [1, 2]


def test_AI_bestMove_simple_forced():
    board = TicTacToe(nest=True)
    ai = AI(board)
    board.setState(False, [0, 0])
    board.setState(False, [0, 1])
    assert ai._bestMove(3)[0] == 3


def test_AI_bestMove_simple_block_forced():
    board = TicTacToe(nest=True)
    ai = AI(board)
    board.setState(True, [0, 0])
    board.setState(True, [0, 1])
    assert ai._bestMove(0) == [0, 2]


def test_AI_bestMove_block_insta_win():
    board = TicTacToe(nest=True)
    ai = AI(board)
    board.setState(False, [0, 0])
    board.setState(False, [0, 1])
    board.setState(True, [2])
    board.setState(True, [5])
    board.setState(True, [8, 1])
    board.setState(True, [8, 4])
    assert ai._bestMove() == [8, 7]


def test_AI_bestMove_own_insta_win():
    board = TicTacToe(nest=True)
    ai = AI(board)
    board.setState(False, [4])
    board.setState(False, [1])
    board.setState(False, [7, 1])
    board.setState(False, [7, 4])
    board.setState(True, [2])
    board.setState(True, [5])
    board.setState(True, [8, 1])
    board.setState(True, [8, 4])
    assert ai._bestMove() == [7, 7]
