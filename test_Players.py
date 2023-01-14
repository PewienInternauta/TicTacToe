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
    assert player.name == "Player1"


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


def test_TerminalInterface_getSegment_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player._getSegment() == 3


def test_TerminalInterface_getSegment_exit(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "exit")
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player._getSegment() is None
    assert player.exit is True


def test_TerminalInterface_getTile_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player._getTile(board) == 3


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
    assert player.chooseMove() == [3, 3]


def test_TerminalInterface_chooseMove_force(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    monkeypatch.setattr("classes.TerminalInterface._drawBoard", lambda _: _)
    board = TicTacToe(nest=True)
    player = TerminalInterface(board)
    assert player.chooseMove(5) == [5, 3]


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
    ai = AI(board, 0)
    assert ai._board == board
    assert ai._difficulty == 0


def test_AI_board_wrong_type():
    board = TileState()
    with pytest.raises(InvalidBoardError):
        AI(board)


def test_AI_difficulty_invalid_type():
    board = TicTacToe()
    with pytest.raises(InvalidDifficultyError):
        AI(board, "d")


def test_AI_difficulty_invalid():
    board = TicTacToe()
    with pytest.raises(InvalidDifficultyError):
        AI(board, 6)


def test_AI_difficulty_invalid_negative():
    board = TicTacToe()
    with pytest.raises(InvalidDifficultyError):
        AI(board, -6)


def test_AI_randomMove():
    board = TicTacToe(nest=True)
    ai = AI(board)
    move = ai._randomMove()
    assert board.tiles[move[0]] in board.moves
    assert board.tiles[move[0]].tiles[move[1]] in board.tiles[move[0]].moves
