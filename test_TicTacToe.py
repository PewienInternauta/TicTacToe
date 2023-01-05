from TicTacToe import TileState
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
