class TileSetError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(f"Cannot setState({args[0]}), state is {args[1]}.")


class StateTypeError(ValueError):
    def __init__(self, *args: object) -> None:
        super().__init__(f"Cannot perform setState({args[0]}).")


class TileIndexError(IndexError):
    def __init__(self, *args: object) -> None:
        super().__init__(f"Index cannot be {args[0]}, max is {args[1]}.")


class InvalidBoardError(TypeError):
    def __init__(self, *args: object) -> None:
        super().__init__(f"{args[0]} is not an instance of TicTacToe.")


class InvalidNameError(ValueError):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class InvalidDifficultyError(ValueError):
    def __init__(self, *args: object) -> None:
        text = f"Unknown difficulty: {args[0]}, {args[1]}."
        super().__init__(text)


class SizeError(ValueError):
    def __init__(self, *args: object) -> None:
        super().__init__(f"Cannot set size to {args[0]}, has to be an int >1.")
