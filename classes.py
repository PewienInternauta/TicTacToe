from errors import (
    TileIndexError,
    TileSetError,
    StateTypeError,
    InvalidNameError,
    InvalidBoardError,
    InvalidDifficultyError,
    SizeError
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
        \nRaises:
        TileSetError if the tile already has a value,
        StateTypeError when given a non-boolean value.
        """
        if not isinstance(value, bool) and value is not None:
            raise StateTypeError(value)
        if self._state is None:
            self._state = value
        else:
            raise TileSetError(self._state)
        return self.state()


class TicTacToe(TileState):
    """
    Class TicTacToe, inherits from TileState. Contains attributes:
    :param size: Map size defaults to 3
    :type size: Integer
    :param tiles: List of TileStates.
    :type tiles: List
    :param nest: Tiles are also TicTacToe objects.
    :type nest: Boolean
    \nHas methods:
    checkWinner(), setState(), isMoveIndexValid()
    """
    def __init__(self, size=3, nest=False) -> None:
        """
        Creates instance of TicTacToe, with a list of TileState objects.
        When nest is toggled, the list contains TicTacToe objects.
        \nAccepts int values for "size" (default: 3),
        boolean for "nest" (default: False), and assigns them.
        \nRaises:
        ValueError for sizes smaller than 2,
        TypeError for values of inappropriate types.
        """
        super().__init__()
        if not isinstance(nest, bool):
            raise TypeError("Nest has to be a boolean.")
        if not isinstance(size, int) or size < 2:
            raise SizeError(size)
        if nest:
            self.tiles = [TicTacToe(size) for _ in range(size*size)]
        else:
            self.tiles = [TileState() for _ in range(size*size)]
        self._size = size
        self.moves = [tile for tile in self.tiles]
        self.nest = nest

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
        and runs checkWinner(). Clears possible moves when
        assigning value to the object.
        \nReturns the state of the object.
        \nRaises:
        TileIndexError for index values different from {0,1,...,8}.
        """
        if indexes is not None and len(indexes) > 0:
            index = indexes.pop(0)
            size = self._size * self._size
            if not isinstance(index, int) or index not in range(0, size):
                raise TileIndexError(index)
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

    def isMoveIndexValid(self, index: int) -> bool:
        """
        Checks whether an index can be used as a valid move.
        """
        if (type(index) != int or
           index not in range(0, self._size*self._size) or
           self.tiles[index] not in self.moves):
            return False
        else:
            return True


class Game(TileState):
    """
    Class Game, inherits from TileState. Contains attributes:
    :param board: Game board
    :type board: TicTacToe
    :param player1: Player1
    :type player1: Player
    :param player2: Player2
    :type player2: Player
    :param turn: Player1's turn
    :type turn: Boolean
    """
    def __init__(self) -> None:
        """
        Creates an instance of Game.
        """
        super().__init__()
        self.board = TicTacToe(nest=True)
        name = input("What's your name? ")
        self.player1 = TerminalInterface(self.board, name)
        self.player2 = AI(self.board)
        self.turn = True
        forced = None
        while len(self.board.moves) > 0:
            if self.turn:
                move = self.player1.chooseMove(forced)
            else:
                move = self.player2.chooseMove(forced)
            if self.player1.exit or self.player2.exit:
                break
            forced = move[1]
            self.board.setState(self.turn, move)
            if not self.board.isMoveIndexValid(forced):
                forced = None
            self.turn = not self.turn
        if self.player1.exit:
            self.setState(False)
        elif self.player2.exit:
            self.setState(True)
        else:
            self.setState(self.board.state())


class Player:
    """
    Interface Player. Contains attributes:
    :param board: Current game board
    :type board: TicTacToe
    :param name: Players name
    :type name: String
    :param exit: Flag to forfeit the game.
    :type exit: Boolean
    """
    def __init__(self, board: TicTacToe, name: str) -> None:
        if not isinstance((board), TicTacToe):
            raise InvalidBoardError(board)
        if type(name) != str:
            raise InvalidNameError(name)
        self._board = board
        self.name = name
        self.exit = False

    def chooseMove(self) -> list:
        pass


class TerminalInterface(Player):
    """
    Class TerminalInterface, inherits from Player.
    \nImplements method:
    chooseMove()
    """
    def __init__(self, board: TicTacToe, name="Player") -> None:
        """
        Creates instance of TerminalInterface, with a board,
        a name (default: Player), and an exit flag set to False.
        \nRaises:
        InvalidBoardError for a board that isn't TicTacToe,
        InvalidNameError for a name that isn't a String
        """
        super().__init__(board, name)
        self._maxIndex = self._board._size * self._board._size - 1

    def chooseMove(self, forced: int = None) -> list:
        """
        Runs _drawBoard(), _getSegment() and _getTile().
        \nReturns a list of indexes for a valid move.
        """
        if forced is not None and not self._board.isMoveIndexValid(forced):
            raise TileIndexError
        self._drawBoard()
        if forced is not None:
            print(f"You have to play in segment nr. {forced}")
            segment = forced
        else:
            segment = self._getSegment()
        if self.exit:
            return None
        if self._board.nest:
            tile = self._getTile(self._board.tiles[segment])
        if self.exit:
            return None
        return [segment, tile]

    def _getTile(self, segment: TicTacToe):
        """
        Gets a tile index for a valid move.
        """
        if not isinstance(segment, TicTacToe):
            raise InvalidBoardError
        tile = input(f"Select a tile [0-{self._maxIndex}]: ")
        try:
            if tile.strip().lower() == "exit":
                self.exit = True
                return None
            index = int(tile)
            if not segment.isMoveIndexValid(index):
                print("This move isn't possible")
            else:
                return index
            return self._getTile(segment)
        except ValueError:
            return self._getTile(segment)

    def _getSegment(self) -> int:
        """
        Gets a segment index for a valid move.
        """
        segment = input(f"Select a segment [0-{self._maxIndex}]: ")
        try:
            if segment.strip().lower() == "exit":
                self.exit = True
                return None
            index = int(segment)
            if not self._board.isMoveIndexValid(index):
                print("This move isn't possible")
            else:
                return index
            return self._getSegment()
        except ValueError:
            return self._getSegment()

    def _drawBoard(self) -> None:
        """
        Prints the whole board on the terminal
        Needs changes
        """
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
        """
        Prints a single row of the board on the terminal.
        """
        line = ""
        iteration = 0
        for tile in row:
            if iteration == 3 or iteration == 6:
                line += "||"
            if tile.state() is True:
                line += "><"
            elif tile.state() is False:
                line += "()"
            else:
                line += "  "
            iteration += 1
        print(line)


class AI(Player):
    """
    Class AI, inherits from Player. Contains additional attributes:
    :param difficulty: AIs difficulty level (defaults to 0)
    :type difficulty: Integer
    \nImplements method:
    chooseMove()
    """
    def __init__(self, board: TicTacToe, difficulty: int = 0) -> None:
        """
        Creates instance of AI, with a board and a difficulty.
        \nRaises:
        InvalidBoardError for a board that isn't TicTacToe,
        InvalidDifficultyError for a difficulty that isn't an Integer,
        or if it's not contained in [0,1]
        """
        super().__init__(board, "AI")
        if type(difficulty) != int or difficulty not in range(0, 2):
            raise InvalidDifficultyError(difficulty)
        self._difficulty = difficulty

    def chooseMove(self, forced: int = None) -> list:
        """
        Depending on the difficulty set runs:
        \n0: randomMove()
        And returns a list of indexes.
        """
        if forced is not None and type(forced) != int:
            raise TileIndexError(forced)
        if self._difficulty == 0:
            return self._randomMove(forced)

    def _randomMove(self, forced: int = None) -> list:
        """
        Generate a list of indexes based on a random valid move.
        """
        indexes = []
        tile = self._board
        if forced is not None:
            indexes.append(forced)
            tile = tile.tiles[forced]
        while type(tile) != TileState:
            chosenTile = choice(tile.moves)
            indexes.append(tile.tiles.index(chosenTile))
            tile = chosenTile
        return indexes
