from classes import Game


def main():
    text = "+-+-+-+-+-+-+-+ +-+-+ +-+-+-+-+-+-+-+-+ +-+-+-+-+-+-+-+-+-+-+\n"
    text += "|W|e|l|c|o|m|e| |t|o| |U|l|t|i|m|a|t|e| |T|i|c|T|a|c|T|o|e|!|\n"
    text += "+-+-+-+-+-+-+-+ +-+-+ +-+-+-+-+-+-+-+-+ +-+-+-+-+-+-+-+-+-+-+"
    print(text)
    game = Game()
    if game.state() is True:
        print(f"{game.player1.name} won!")
    elif game.state() is False:
        print(f"{game.player2.name} won!")
    else:
        print("Nobody won...")


if __name__ == "__main__":
    main()
