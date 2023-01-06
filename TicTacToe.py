from errors import TileSetError


class TileState:
    """
    Class TileState. Contains attributes:
    :param state: State of the tile
    :type state: bool
    :param parent: Parent object
    :type parent: TicTacToe
    \nHas methods:
    state(), setState()
    """
    def __init__(self, parent=None) -> None:
        """
        Creates instance of TileState.
        Sets state to None.
        Sets parent to a given TicTacToe object (default: None).
        Raises TypeError for non TicTacToe objects as parent values.
        """
        if parent is not None and not isinstance(parent, TicTacToe):
            raise TypeError("Parent has to be of type TicTacToe")
        self._state = None
        self._parent = parent

    def state(self) -> bool:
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
            raise TypeError("Value given to set has to be a boolean.")
        if self._state is None:
            self._state = value
            if self._parent is not None:
                self._parent.checkWinner()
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
    def __init__(self, size=3, nest=False, parent=None) -> None:
        """
        Creates instance of TicTacToe, with a list of TileState objects.
        When nest is toggled, the list contains TicTacToe objects.
        \nAccepts int values for "size" (default: 3),
        and for boolean "nest" (default: False).
        \nRaises ValueError for sizes smaller than 2.
        Raises TypeError for values of inappropriate types.
        """
        super().__init__(parent)
        if not isinstance(size, int) or not isinstance(nest, bool):
            raise TypeError("Size has to be an int, nest has to be a boolean.")
        if size < 2:
            raise ValueError("SIze cannot be smaller than 2.")
        if nest:
            self.tiles = [TicTacToe(parent=self) for _ in range(size*size)]
        else:
            self.tiles = [TileState(parent=self) for _ in range(size*size)]
        self._size = size

    def checkWinner(self) -> bool:
        """
        Checks whether there is a winner.
        If so, sets the objects state to the winning value, and returns it.
        """
        if self.state() is not None:
            return self.state()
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
