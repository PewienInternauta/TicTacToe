from errors import TileSetError


class TileState:
    """
    Class TileState. Contains attributes

    :param state: State of the tile
    :type state: bool
    """
    def __init__(self) -> None:
        """
        Creates instance of TileState.
        Sets state to None.
        """
        self._state = None

    def state(self):
        """
        Returns the state of the tile.
        """
        return self._state

    def setState(self, value: bool):
        """
        Sets tile state to a boolean value.
        Raises TileSetError if the tile already has a value.
        Raises TypeError when given a non-boolean value.
        """
        if not isinstance(value, bool):
            raise TypeError
        if self._state is None:
            self._state = value
        else:
            raise TileSetError
