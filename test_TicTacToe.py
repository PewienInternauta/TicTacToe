from classes import TileState, TicTacToe, TerminalInterface
from errors import (
    TileSetError,
    StateTypeError,
    TileIndexError
    )
import pytest


def test_TileState_state():
    tile = TileState()
    assert tile.state() is None


def test_TileState_setState_true():
    tile = TileState()
    tile.setState(True)
    assert tile.state()


def test_TileState_setState_false():
    tile = TileState()
    tile.setState(False)
    assert not tile.state()


def test_TileState_setState_invalid_type():
    tile = TileState()
    with pytest.raises(StateTypeError):
        tile.setState("Fact")


def test_TileState_setState_again():
    tile = TileState()
    tile.setState(True)
    assert tile.state()
    with pytest.raises(TileSetError):
        tile.setState(True)


def test_TicTacToe_creator():
    board = TicTacToe()
    assert board.state() is None
    for tile in board.tiles:
        assert tile.state() is None


def test_TicTacToe_big_map():
    board = TicTacToe(5)
    assert board.state() is None
    for tile in board.tiles:
        assert tile.state() is None


def test_TicTacToe_too_small():
    with pytest.raises(ValueError):
        TicTacToe(-1)


def test_TicTacToe_size_wrong_type():
    with pytest.raises(TypeError):
        TicTacToe("5")


def test_TicTacToe_checkWinner_empty():
    board = TicTacToe()
    assert board.checkWinner() is None


def test_TictacToe_checkWinner_ongoing():
    board = TicTacToe()
    board.tiles[4].setState(True)
    assert board.checkWinner() is None


def test_TicTacToe_checkWinner_first_row():
    board = TicTacToe()
    for index in range(3):
        board.tiles[index].setState(True)
    assert board.checkWinner()


def test_TicTacToe_checkWinner_second_row():
    board = TicTacToe()
    for index in range(3):
        board.tiles[3+index].setState(False)
    assert not board.checkWinner()


def test_TicTacToe_checkWinner_third_row():
    board = TicTacToe()
    for index in range(3):
        board.tiles[6+index].setState(True)
    assert board.checkWinner()


def test_TicTacToe_checkWinner_horizontal_big():
    board = TicTacToe(5)
    for index in range(5):
        board.tiles[5+index].setState(True)
    assert board.checkWinner()


def test_TicTacToe_checkWinner_first_column():
    board = TicTacToe()
    for index in range(3):
        board.tiles[index*3].setState(True)
    assert board.checkWinner()


def test_TicTacToe_checkWinner_second_column():
    board = TicTacToe()
    for index in range(3):
        board.tiles[index*3+1].setState(True)
    assert board.checkWinner()
    assert board.state()


def test_TicTacToe_checkWinner_third_column():
    board = TicTacToe()
    for index in range(3):
        board.tiles[index*3+2].setState(False)
    assert board.checkWinner() is False
    assert board.state() is False


def test_TicTacToe_checkWinner_vertical_big():
    board = TicTacToe(5)
    for index in range(5):
        board.tiles[index*5].setState(True)
    assert board.checkWinner()
    assert board.state()
    assert len(board.moves) == 0


def test_TicTacToe_checkWinner_nested():
    board = TicTacToe(nest=True)
    for outer in range(3):
        for index in range(3):
            board.tiles[outer].tiles[index*3+1].setState(True)
        board.tiles[outer].checkWinner()
    assert board.checkWinner()
    assert board.state()


def test_TicTacToe_setState_self():
    board = TicTacToe()
    assert board.setState(True)
    assert board.state()


def test_TicTacToe_setState_self_false():
    board = TicTacToe()
    assert board.setState(False) is False
    assert board.state() is False


def test_TicTacToe_setState_typical():
    board = TicTacToe()
    board.setState(False, [1])
    assert board.tiles[1].state() is False
    assert board.tiles[1] not in board.moves


def test_TicTacToe_setState_self_invalid_type():
    board = TicTacToe()
    with pytest.raises(StateTypeError):
        board.setState(1)


def test_TicTacToe_setState_child_invalid_type():
    board = TicTacToe()
    with pytest.raises(StateTypeError):
        board.setState(1, [1])


def test_TicTacToe_setState_index_too_big():
    board = TicTacToe()
    with pytest.raises(TileIndexError):
        board.setState(True, [10])


def test_TicTacToe_setState_index_too_small():
    board = TicTacToe()
    with pytest.raises(TileIndexError):
        board.setState(True, [-1])


def test_TictacToe_setState_index_invalid_type():
    board = TicTacToe()
    with pytest.raises(TileIndexError):
        board.setState(True, [2.4])


def test_TicTacToe_setState_indexes_not_a_list():
    board = TicTacToe()
    with pytest.raises(TypeError):
        board.setState(True, 1)


def test_TicTacToe_setState_too_many_indexes():
    board = TicTacToe()
    board.setState(False, [1, 2, 4])
    assert board.tiles[1].state() is False
    assert board.tiles[1] not in board.moves


def test_TicTacToe_checkWinner_automatic():
    board = TicTacToe()
    for index in range(3):
        board.setState(False, [index])
    assert board.state() is False


def test_TicTacToe_checkWinner_automatic_nested():
    board = TicTacToe(nest=True)
    for index in range(9):
        assert board.state() is None
        board.setState(False, [index // 3, index % 3])
    assert board.state() is False


def test_TicTacToe_typical():
    board = TicTacToe()
    board.tiles[0].setState(True)
    board.tiles[1].setState(False)
    board.tiles[4].setState(True)
    board.tiles[8].setState(False)
    board.tiles[3].setState(True)
    board.tiles[5].setState(False)
    board.tiles[6].setState(True)
    assert board.checkWinner()
    assert board.state()


def test_TicTacToe_nest():
    board = TicTacToe(nest=True)
    for map in board.tiles:
        assert map.state() is None
        for tile in map.tiles:
            assert tile.state() is None
    board.tiles[0].tiles[1].setState(True)
    assert board.tiles[0].tiles[1].state()


def test_TicTacToe_moves():
    board = TicTacToe()
    assert board.tiles[1] in board.moves
    board.setState(True, [1])
    assert board.tiles[1] not in board.moves


def test_TicTacToe_moves_all():
    board = TicTacToe()
    for index in range(9):
        assert board.tiles[index] in board.moves
    board.setState(True, [0])
    assert board.tiles[0] not in board.moves
    for index in range(1, 9):
        assert board.tiles[index] in board.moves


def test_TicTacToe_moves_nested():
    board = TicTacToe(nest=True)
    for index in range(3):
        board.setState(True, [0, index])
    assert board.tiles[0]
    assert board.tiles[0] not in board.moves


def test_TerminalInterface_name():
    board = TicTacToe()
    player = TerminalInterface(board, "Kazik")
    assert player.name == "Kazik"


def test_TerminalInterface_checkMove():
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player._checkMove([1])


def test_TerminalInterface_checkMove_false():
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player._checkMove([1])
    board.setState(True, [1])
    assert not player._checkMove([1])


def test_TerminalInterface_checkMove_nested():
    board = TicTacToe(nest=True)
    player = TerminalInterface(board)
    assert player._checkMove([1, 4])
    board.setState(True, [1, 4])
    assert not player._checkMove([1, 4])


def test_TerminalInterface_checkMove_nested_false():
    board = TicTacToe(nest=True)
    player = TerminalInterface(board)
    assert player._checkMove([1, 4])
    board.setState(True, [1])
    assert not player._checkMove([1, 4])
    assert not player._checkMove([1])


def test_TerminalInterface_checkMove_too_many_indexes():
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player._checkMove([1, 5, 2])
    board.setState(True, [1])
    assert not player._checkMove([1, 5, 2])


def test_TerminalInterface_chooseMove(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "1")
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player.chooseMove() == [1]


def test_TerminalInterface_chooseMove_spaces(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "    1")
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player.chooseMove() == [1]


def test_TerminalInterface_chooseMove_junk(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "asd&& @1y^")
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player.chooseMove() == [1]


def test_TerminalInterface_chooseMove_multiple(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "11 2")
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player.chooseMove() == [1, 1, 2]


def test_TerminalInterface_chooseMove_multiple_junk(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "dfs 1%#5# w@3")
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player.chooseMove() == [1, 5, 3]


def test_TerminalInterface_chooseMove_multiple_nine(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "dfs 19%#5# w@3")
    board = TicTacToe()
    player = TerminalInterface(board)
    assert player.chooseMove() == [1, 5, 3]
