from TicTacToe import TileState, TicTacToe
from errors import TileSetError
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
    with pytest.raises(TypeError):
        tile.setState("Fact")


def test_TileState_setState_again():
    tile = TileState()
    tile.setState(True)
    assert tile.state()
    with pytest.raises(TileSetError):
        tile.setState(True)


def test_TileState_parent():
    board = TicTacToe()
    tile = TileState(board)
    assert tile._parent == board


def test_TileState_parent_incorrect_type():
    with pytest.raises(TypeError):
        TileState(9)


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


def test_TicTacToe_checkWinner_third_column():
    board = TicTacToe()
    for index in range(3):
        board.tiles[index*3+2].setState(False)
    assert not board.checkWinner()


def test_TicTacToe_checkWinner_vertical_big():
    board = TicTacToe(5)
    for index in range(5):
        board.tiles[index*5].setState(True)
    assert board.checkWinner()


def test_TicTacToe_checkWinner_automatic():
    board = TicTacToe()
    for index in range(3):
        board.tiles[index*3].setState(False)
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
