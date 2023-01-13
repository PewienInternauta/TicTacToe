from classes import TicTacToe, AI, TerminalInterface


def main():
    board = TicTacToe(nest=True)
    name = input("What's your name? ")
    interface = TerminalInterface(board, name)
    # player2 = AI(board)
    while len(board.moves) > 0 and not interface.exit:
        move = interface.chooseMove()
        if move is not None:
            board.setState(True, move)
    if board.state() is True:
        print(f"{interface.name} won!")
    elif board.state() is False or interface.exit:
        print("AI won!")
    else:
        print("Nobody won...")


if __name__ == "__main__":
    main()
