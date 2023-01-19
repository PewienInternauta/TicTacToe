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
            raise TileSetError(value, self._state)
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
        tiles = self.tiles
        for index in range(size):
            # horizontal check
            states = [tiles[size*index+shift].state() for shift in range(size)]
            if states[0] is not None and states.count(states[0]) == size:
                return self.setState(states[0])
            # vertical check
            states = [tiles[index+shift*size].state() for shift in range(size)]
            if states[0] is not None and states.count(states[0]) == size:
                return self.setState(states[0])
        # diagonal check
        states = [tiles[shift*(size+1)].state() for shift in range(size)]
        if states[0] is not None and states.count(states[0]) == size:
            return self.setState(states[0])
        states = [tiles[size-1+shift*(size-1)].state() for shift in range(size)]
        if states[0] is not None and states.count(states[0]) == size:
            return self.setState(states[0])
        return None

    def setState(self, value: bool, indexes: list = None) -> bool:
        """
        Based on a list of indexes sets a tile state to a given value,
        and runs checkWinner(). Clears possible moves when
        assigning value to the object.
        \nReturns the state of the object.
        \nRaises:
        TileIndexError for invalid index values.
        """
        if indexes is not None and len(indexes) > 0:
            index = indexes.pop(0)
            size = self._size * self._size
            if not isinstance(index, int) or index not in range(0, size):
                raise TileIndexError(index, size - 1)
            tile = self.tiles[index]
            if type(tile) == TileState:
                state = tile.setState(value)
            else:
                state = tile.setState(value, indexes)
            if state is not None or (isinstance(tile, TicTacToe) and
                                     len(tile.moves) == 0):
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


class Player:
    """
    Interface Player. Contains attributes:
    :param board: Current game board
    :type board: TicTacToe
    :param name: Players name
    :type name: String
    :param exit: Flag to forfeit the game.
    :type exit: Boolean
    :param value: Players mark value
    :type value: Boolean
    """
    def __init__(self, board: TicTacToe, name: str, value: bool) -> None:
        if not isinstance((board), TicTacToe):
            raise InvalidBoardError(board)
        if type(name) != str:
            raise InvalidNameError(name)
        self._board = board
        self.name = name
        self.exit = False
        self.value = value

    def chooseMove(self) -> list:
        pass


class TerminalInterface(Player):
    """
    Class TerminalInterface, inherits from Player.
    \nImplements method:
    chooseMove()
    """
    def __init__(self, board: TicTacToe, name="Player",
                 value: bool = True) -> None:
        """
        Creates instance of TerminalInterface, with a board,
        a name (default: Player), and an exit flag set to False.
        \nRaises:
        InvalidBoardError for a board that isn't TicTacToe,
        InvalidNameError for a name that isn't a String
        """
        super().__init__(board, name, value)
        self._maxIndex = self._board._size * self._board._size - 1

    def chooseMove(self, forced: int = None) -> list:
        """
        Runs _drawBoard(), _getSegment() and _getTile().
        \nReturns a list of indexes for a valid move.
        """
        if forced is not None and not self._board.isMoveIndexValid(forced):
            raise TileIndexError(forced, self._maxIndex)
        self._drawBoard()
        if forced is not None:
            print(f"You have to play in segment nr. {forced + 1}")
            segment = forced
        else:
            segment = self._getTile(self._board)
        if self.exit:
            return None
        if self._board.nest:
            tile = self._getTile(self._board.tiles[segment])
        if self.exit:
            return None
        return [segment, tile]

    def _getTile(self, segment: TicTacToe):
        """
        Gets a tile or segment index for a valid move.
        """
        if not isinstance(segment, TicTacToe):
            raise InvalidBoardError(segment)
        if segment == self._board:
            text = "segment"
        else:
            text = "tile"
        tile = input(f"{self.name} select a {text} [1-{self._maxIndex + 1}]: ")
        try:
            if tile.strip().lower() == "exit":
                self.exit = True
                return None
            index = int(tile) - 1
            if not segment.isMoveIndexValid(index):
                print("This move isn't possible")
            else:
                return index
            return self._getTile(segment)
        except ValueError:
            return self._getTile(segment)

    def _drawBoard(self) -> None:
        """
        Prints the whole board on the terminal.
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
    def __init__(self, board: TicTacToe, name: str = "AI",
                 value: bool = False, difficulty: int = 0) -> None:
        """
        Creates instance of AI, with a board and a difficulty.
        \nRaises:
        InvalidBoardError for a board that isn't TicTacToe,
        InvalidDifficultyError for a difficulty that isn't an Integer,
        or if it's not contained in [0,1]
        """
        self._difficulties = [0, 1]
        super().__init__(board, name, value)
        if type(difficulty) != int or difficulty not in self._difficulties:
            raise InvalidDifficultyError(difficulty, self._difficulties)
        self._difficulty = difficulty

    def chooseMove(self, forced: int = None) -> list:
        """
        Depending on the difficulty set runs:
        \n0: randomMove()
        \n1: bestMove()
        And returns a list of indexes.
        """
        if forced is not None and type(forced) != int:
            maxIndex = self._board._size * self._board._size - 1
            raise TileIndexError(forced, maxIndex)
        if self._difficulty == 0:
            return self._randomMove(forced)
        if self._difficulty == 1:
            return self._bestMove(forced)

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

    def _winningMoves(self, board: TicTacToe, value: bool) -> list:
        """
        Returns a list of tile indexes that lead to a win for a given value.
        """
        if not isinstance(board, TicTacToe):
            raise InvalidBoardError(board)
        size = board._size
        tiles = board.tiles
        winningMoves = []
        for index in range(size):
            # horizontal check
            states = [tiles[size*index+shift].state() for shift in range(size)]
            if states.count(value) == size - 1 and states.count(None) == 1:
                stateIndex = states.index(None)
                boardIndex = size * index + stateIndex
                if boardIndex not in winningMoves:
                    winningMoves.append(boardIndex)
            # vertical check
            states = [tiles[index+size*shift].state() for shift in range(size)]
            if states.count(value) == size - 1 and states.count(None) == 1:
                stateIndex = states.index(None)
                boardIndex = index + size * stateIndex
                if boardIndex not in winningMoves:
                    winningMoves.append(boardIndex)
        # diagonal check
        states = [tiles[shift*(size+1)].state() for shift in range(size)]
        if states.count(value) == size - 1 and states.count(None) == 1:
            stateIndex = states.index(None)
            boardIndex = stateIndex * (size + 1)
            if boardIndex not in winningMoves:
                winningMoves.append(boardIndex)
        states = [tiles[size-1+shift*(size-1)].state() for shift in range(size)]
        if states.count(value) == size - 1 and states.count(None) == 1:
            stateIndex = states.index(None)
            boardIndex = size - 1 + stateIndex * (size - 1)
            if boardIndex not in winningMoves:
                winningMoves.append(boardIndex)
        winningMoves.sort()
        return winningMoves

    def _bestMove(self, forced: int = None) -> list:
        """
        Generates two indexes for a best* move, when two or more moves
        appear to be equally good, chooses one at random.
        """
        tiles = self._board.tiles

        def _updateCombinations(value: bool):
            # updates dictionaries
            for segment in self._board.moves:
                segmentIndex = tiles.index(segment)
                # tiles that give a win on the segment
                winning = self._winningMoves(segment, value)
                if len(winning) > 0:
                    if (segmentIndex in gameWinSegmentsAI or
                       segmentIndex in gameWinSegmentsFoe):
                        # insta win (take or block)
                        return [segmentIndex, choice(winning)]
                    # combinations of indexes that lead to a win in a segment
                    allWinPairs.update({segmentIndex: winning})
                    bestWinningAI = _makeItHard(winning)
                    if bestWinningAI is not None:
                        # prefered combinations of indexes
                        bestWinPairs.update({segmentIndex: bestWinningAI})

        def _makeItHard(winningTiles: list) -> int:
            # checks which index on the list won't allow the opponent to
            # secure / block another segment
            tile = None
            for segmentIndex in winningTiles:
                segmentSecure = self._winningMoves(tiles[segmentIndex], self.value)
                segmentSecure.extend(
                    self._winningMoves(tiles[segmentIndex], not self.value)
                )
                if (len(segmentSecure) == 0 and
                   tiles[segmentIndex] in self._board.moves):
                    tile = segmentIndex
                    break
            return tile

        def _choose(pairs: dict):
            # chooses a pair indexes from a dictionary of index:[indexes]
            keys = [key for key in pairs.keys()]
            key = choice(keys)
            if type(pairs[key]) == int:
                return [key, pairs[key]]
            return [key, choice(pairs[key])]

        # segments that that lead to a general win
        gameWinSegmentsAI = self._winningMoves(self._board, self.value)
        gameWinSegmentsFoe = self._winningMoves(self._board, not self.value)
        if forced is None:
            allWinPairs = {}
            bestWinPairs = {}
            win = _updateCombinations(self.value)
            if win is not None:
                return win
            for segment in gameWinSegmentsFoe:
                # quick block on opponents insta win
                block = self._winningMoves(tiles[segment], not self.value)
                if len(block) > 0:
                    return [segment, choice(block)]
            if len(bestWinPairs) > 0:
                # if a prefered combination exists, choose it
                return _choose(bestWinPairs)
            elif len(allWinPairs) > 0:
                # if any winning combination exists, choose it
                return _choose(allWinPairs)
            else:
                # ai cannot win a segment => check blocking possibilities
                _updateCombinations(not self.value)
                if len(bestWinPairs) > 0:
                    # if a prefered combination exists, choose it
                    return _choose(bestWinPairs)
                elif len(allWinPairs) > 0:
                    # if any winning combination exists, choose it
                    return _choose(allWinPairs)
                else:
                    segmentIndexes = []
                    for chosenSegment in self._board.moves:
                        segmentIndex = tiles.index(chosenSegment)
                        moveIndexes = [
                            tiles[segmentIndex].tiles.index(move)
                            for move in tiles[segmentIndex].moves
                        ]
                        index = _makeItHard(moveIndexes)
                        if index is not None:
                            return [chosenSegment, index]
                        segmentIndexes.append(segmentIndex)
                    segmentIndex = choice(segmentIndexes)
                    tile = choice(tiles[segmentIndex].moves)
                    tileIndex = tiles[segmentIndex].tiles.index(tile)
                    return [segmentIndex, tileIndex]
        else:
            segment = tiles[forced]
            # gets a list of winning tiles for ai
            winningAI = self._winningMoves(segment, self.value)
            if len(winningAI) > 0:
                index = _makeItHard(winningAI)
                if index is None:
                    # if none are found chooses a random winning tile
                    index = choice(winningAI)
            else:
                winningFoe = self._winningMoves(segment, not self.value)
                if len(winningFoe) > 0:
                    index = _makeItHard(winningFoe)
                    if index is None:
                        # if none are found chooses a random winning tile
                        index = choice(winningFoe)
                else:
                    moveIndexes = [
                        segment.tiles.index(move)
                        for move in segment.moves
                    ]
                    index = _makeItHard(moveIndexes)
                    if index is None:
                        index = choice(moveIndexes)
            return [forced, index]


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
        self.turn = True
        self.player1 = self._setup(self.turn)
        self.player2 = self._setup(not self.turn)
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
        self.player1._drawBoard()
        if self.player1.exit:
            self.setState(False)
        elif self.player2.exit:
            self.setState(True)
        else:
            self.setState(self.board.state())

    def _setup(self, turn: bool) -> Player:
        """
        Creates both players based input from the terminal.
        """
        text = "Select Player2:\n2:Player\n1:Smart AI\n0:Random AI\n"
        if turn:
            setting = "2"
        else:
            setting = input(text)
        try:
            digit = int(setting)
            if digit == 2:
                name = input("What's your name? ")
                return TerminalInterface(self.board, name, turn)
            elif digit == 1 or digit == 0:
                return AI(self.board, value=turn, difficulty=digit)
            else:
                return self._setup(turn)
        except ValueError:
            return self._setup(turn)
