class TileSetError(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class StateTypeError(ValueError):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class TileIndexError(IndexError):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class InvalidBoardError(TypeError):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class InvalidNameError(ValueError):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class InvalidDifficultyError(ValueError):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)


class SizeError(ValueError):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)
