from classes import TicTacToe, AI, TerminalInterface


def main():
    board = TicTacToe(nest=True)
    name = input("What's your name? ")
    interface = TerminalInterface(board, name)
    player2 = AI(board)
    playersTurn = True
    forced = None
    while len(board.moves) > 0 and not interface.exit:
        if playersTurn:
            move = interface.chooseMove(forced)
        else:
            move = player2.chooseMove(forced)
        if move is not None:
            forced = move[1]
            board.setState(playersTurn, move)
            if not board.isMoveIndexValid(forced):
                forced = None
        playersTurn = not playersTurn
    if board.state() is True:
        print(f"{interface.name} won!")
    elif board.state() is False or interface.exit:
        print("AI won!")
    else:
        print("Nobody won...")


if __name__ == "__main__":
    main()
