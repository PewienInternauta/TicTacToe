from classes import Game


def main():
    game = Game()
    if game.state() is True:
        print(f"{game.player1.name} won!")
    elif game.state() is False:
        print(f"{game.player2.name} won!")
    else:
        print("Nobody won...")


if __name__ == "__main__":
    main()
