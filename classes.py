from errors import (
    TileIndexError,
    TileSetError,
    StateTypeError
)
from random import choice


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
            self.tiles = [TicTacToe() for _ in range(size*size)]
        else:
            self.tiles = [TileState() for _ in range(size*size)]
        self._size = size
        self.moves = [tile for tile in self.tiles]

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
            values = [self.tiles[size*index+shift].state() for shift in range(size)]
            if values[0] is not None and values.count(values[0]) == size:
                self.setState(values[0])
            # vertical check
            values = [self.tiles[index+shift*size].state() for shift in range(size)]
            if values[0] is not None and values.count(values[0]) == size:
                self.setState(values[0])
        # diagonal check
        values = [self.tiles[shift*(size+1)].state() for shift in range(size)]
        if values[0] is not None and values.count(values[0]) == size:
            self.setState(values[0])
        values = [self.tiles[size-1+shift*(size-1)].state() for shift in range(size)]
        if values[0] is not None and values.count(values[0]) == size:
            self.setState(values[0])
        return self.state()

    def setState(self, value: bool, indexes: list = None) -> bool:
        """
        Based on a list of indexes sets a tile state to a given value,
        and runs checkWinner(). Returns the state of the object.
        Clears possible moves when assigning value to the object.
        Raises TileIndexError for index values different from {0,1,...,8}.
        """
        if indexes is not None and len(indexes) > 0:
            index = indexes.pop(0)
            if not isinstance(index, int) or index < 0 or index > 8:
                raise TileIndexError
            tile = self.tiles[index]
            if type(tile) == TileState:
                state = tile.setState(value)
            else:
                state = tile.setState(value, indexes)
            if state is not None:
                self.moves.remove(tile)
            return self.checkWinner()
        else:
            state = super().setState(value)
            self.moves.clear()
            return state


class TerminalInterface:
    """
    Class TerminalInterface. Contains attributes:
    :param board: Current game board
    :type board: TicTacToe
    :param name: Players name (defaults to Player1)
    :type name: String
    :param exit: Flag to forfeit the game.
    :type exit: Boolean
    \nHas methods:
    chooseMove()
    """
    def __init__(self, board: TicTacToe, name="Player1") -> None:
        """
        Creates instance of TerminalInterface, with a board,
        a name (default: Player1), and an exit flag set to False.
        """
        self._board = board
        self.name = name
        self.exit = False

    def chooseMove(self) -> list:
        """
        Runs drawBoard().
        Gets input via terminal. Runs _checkMove() to ensure it's valid.
        Loops until a valid input is given.
        """
        indexes = []
        self._drawBoard()
        while len(indexes) == 0:
            string = input("Choose your tile: ")
            if string.lower() == "exit":
                self.exit = True
                return None
            for character in string:
                if character.isdigit() and character != "9":
                    indexes.append(int(character))
            if not self._checkMove(indexes):
                indexes.clear()
        return indexes

    def _checkMove(self, indexes: list) -> bool:
        """
        Checks whether a given list of indexes
        leads to a TileState object on the board.
        """
        board = self._board
        for index in indexes:
            tile = board.tiles[index]
            if tile in board.moves:
                board = tile
            else:
                return False
            if type(board) == TileState:
                return True

    def _drawBoard(self) -> None:
        board = self._board
        for row in range(3):
            row1 = []
            row2 = []
            row3 = []
            for column in range(3):
                row1.extend(board.tiles[row*3+column].tiles[:3])
                row2.extend(board.tiles[row*3+column].tiles[3:6])
                row3.extend(board.tiles[row*3+column].tiles[6:])
            self._drawRow(row1)
            self._drawRow(row2)
            self._drawRow(row3)
            if row != 2:
                print("----------------------")

    def _drawRow(self, row: list):
        line = ""
        iteration = 0
        for tile in row:
            if iteration == 3 or iteration == 6:
                line += "||"
            if tile.state() is True:
                line += "()"
            elif tile.state() is False:
                line += "><"
            else:
                line += "  "
            iteration += 1
        print(line)


class AI:
    def chooseMove(self) -> list:
        pass
