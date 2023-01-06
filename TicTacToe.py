from errors import TileSetError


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


class TicTacToe(TileState):
    """
    Class TicTacToe, inherits from TileState. Contains attributes:
    :param size: Map size defaults to 3
    :type size: int
    :param tiles: List of TileStates.
    :type tiles: list
    \nHas methods:
    checkWinner()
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
        if not isinstance(size, int) or not isinstance(nest, bool):
            raise TypeError
        if size < 2:
            raise ValueError
        super().__init__()
        if nest:
            self.tiles = [TicTacToe() for _ in range(size*size)]
        else:
            self.tiles = [TileState() for _ in range(size*size)]
        self._size = size

    def checkWinner(self):
        """
        Checks whether there is a winner.
        If so, sets the objects state to the winning value, and returns it.
        """
        size = self._size
        for index in range(size):
            # horizontal check
            values = [self.tiles[size*index+shift].state() for shift in range(size)]
            if values[0] is not None and values.count(values[0]) == size:
                self.setState(values[0])
                return values[0]
            # vertical check
            values = [self.tiles[index+shift*size].state() for shift in range(size)]
            if values[0] is not None and values.count(values[0]) == size:
                self.setState(values[0])
                return values[0]
        # diagonal check
        values = [self.tiles[shift*(size+1)].state() for shift in range(size)]
        if values[0] is not None and values.count(values[0]) == size:
            self.setState(values[0])
            return values[0]
        values = [self.tiles[size-1+shift*(size-1)].state() for shift in range(size)]
        if values[0] is not None and values.count(values[0]) == size:
            self.setState(values[0])
            return values[0]
