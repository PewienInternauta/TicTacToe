from errors import (
    TileIndexError,
    TileSetError,
    StateTypeError
)


class TileState:
    """
    Class TileState. Contains attributes:
    :param state: State of the tile
    :type state: bool
    \nHas methods:
    state(), setState()
    """
    def __init__(self) -> None:
        """
        Creates instance of TileState.
        Sets state to None.
        """
        self._state = None

    def state(self) -> bool:
        """
        Returns the state of the tile.
        """
        return self._state

    def setState(self, value: bool):
        """
        Sets tile state to a given boolean value, and returns it.
        Raises TileSetError if the tile already has a value.
        Raises StateTypeError when given a non-boolean value.
        """
        if not isinstance(value, bool):
            raise StateTypeError
        if self._state is None:
            self._state = value
        else:
            raise TileSetError
        return self.state()


class TicTacToe(TileState):
    """
    Class TicTacToe, inherits from TileState. Contains attributes:
    :param size: Map size defaults to 3
    :type size: int
    :param tiles: List of TileStates.
    :type tiles: list
    \nHas methods:
    checkWinner(), setState()
    """
    def __init__(self, size=3, nest=False) -> None:
        """
        Creates instance of TicTacToe, with a list of TileState objects.
        When nest is toggled, the list contains TicTacToe objects.
        \nAccepts int values for "size" (default: 3),
        and for boolean "nest" (default: False).
        \nRaises ValueError for sizes smaller than 2.
        Raises TypeError for values of inappropriate types.
        """
        super().__init__()
        if not isinstance(size, int) or not isinstance(nest, bool):
            raise TypeError("Size has to be an int, nest has to be a boolean.")
        if size < 2:
            raise ValueError("Size cannot be smaller than 2.")
        if nest:
            self._tiles = [TicTacToe() for _ in range(size*size)]
        else:
            self._tiles = [TileState() for _ in range(size*size)]
        self._size = size
        self.moves = [tile for tile in self._tiles]

    def checkWinner(self) -> bool:
        """
        Checks whether there is a winner.
        If so, sets the objects state to the winning value.
        Returns the objects state.
        """
        if self.state() is not None:
            return self.state()
        size = self._size
        for index in range(size):
            # horizontal check
            values = [self._tiles[size*index+shift].state() for shift in range(size)]
            if values[0] is not None and values.count(values[0]) == size:
                self.setState(values[0])
            # vertical check
            values = [self._tiles[index+shift*size].state() for shift in range(size)]
            if values[0] is not None and values.count(values[0]) == size:
                self.setState(values[0])
        # diagonal check
        values = [self._tiles[shift*(size+1)].state() for shift in range(size)]
        if values[0] is not None and values.count(values[0]) == size:
            self.setState(values[0])
        values = [self._tiles[size-1+shift*(size-1)].state() for shift in range(size)]
        if values[0] is not None and values.count(values[0]) == size:
            self.setState(values[0])
        return self.state()

    def setState(self, value: bool, indexes: list = None) -> bool:
        """
        Based on a list of indexes sets a tile state to a given value,
        and runs checkWinner(). Returns the state of the object.
        Raises TileIndexError for index values different from {0,1,...,8}.
        """
        if indexes is not None and len(indexes) > 0:
            index = indexes.pop(0)
            if not isinstance(index, int) or index < 0 or index > 8:
                raise TileIndexError
            tile = self._tiles[index]
            if not isinstance(tile, TicTacToe):
                state = tile.setState(value)
            else:
                state = tile.setState(value, indexes)
            if state is not None:
                self.moves.remove(tile)
            return self.checkWinner()
        else:
            state = super().setState(value)
            return state
