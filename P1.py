class P1Random:
    def __init__(self):
        self._next = 0
        self._MULTIPLIER = 1103515245
        self._ADDEND = 12345
        self._DIVISOR = 65536

    def next_short(self, limit=2**15 - 1):
        self._next = (self._next * self._MULTIPLIER + self._ADDEND) % 2**64
        if self._next > 2**63 - 1:
            self._next -= 2**64

        value = int(self._next / self._DIVISOR) % 2**64
        if value > 2**63 - 1:
            value -= 2**64
        if value < 0:
            value = value % limit - limit
        else:
            value = value % limit
        return abs(value)

    def next_int(self, limit=2**31 - 1):
        val = self.next_short() << 16
        val %= 2**32
        if val > 2**31 - 1:
            val -= 2**32
        return (val | self.next_short()) % limit


def get_card_name(card_value):
    card_names = {1: "ACE!", 11: "JACK!", 12: "QUEEN!", 13: "KING!"}
    return (card_names.get(card_value, f"{card_value}!"), 10 if card_value in [11, 12, 13] else card_value)


def main():
    rng = P1Random()
    game_count = 0
    player_wins = 0
    dealer_wins = 0
    ties = 0

    while True:
        game_count += 1
        print(f"START GAME #{game_count}")

        player_hand = 0
        card_value = rng.next_int(13) + 1
        card_name, card_points = get_card_name(card_value)
        player_hand += card_points
        print(f"Your card is a {card_name}")
        print(f"Your hand is: {player_hand}\n")

        while True:
            print("1. Get another card")
            print("2. Hold hand")
            print("3. Print statistics")
            print("4. Exit")

            try:
                choice = int(input("Choose an option: "))
            except ValueError:
                choice = 0

            if choice == 1:
                card_value = rng.next_int(13) + 1
                card_name, card_points = get_card_name(card_value)
                player_hand += card_points
                print(f"\nYour card is a {card_name}")
                print(f"Your hand is: {player_hand}\n")

                if player_hand == 21:
                    print("BLACKJACK! You win!\n")
                    player_wins += 1
                    break
                elif player_hand > 21:
                    print("You exceeded 21! You lose.\n")
                    dealer_wins += 1
                    break

            elif choice == 2:
                dealer_hand = rng.next_int(11) + 16
                print(f"\nDealer's hand: {dealer_hand}")
                print(f"Your hand is: {player_hand}\n")

                if dealer_hand > 21 or player_hand > dealer_hand:
                    print("You win!\n")
                    player_wins += 1
                elif dealer_hand == player_hand:
                    print("It's a tie! No one wins!\n")
                    ties += 1
                else:
                    print("Dealer wins!\n")
                    dealer_wins += 1
                break

            elif choice == 3:
                total_games = player_wins + dealer_wins + ties  # Only count completed games
                win_percentage = (player_wins / total_games) * 100 if total_games > 0 else 0
                print(f"\nNumber of Player wins: {player_wins}")
                print(f"Number of Dealer wins: {dealer_wins}")
                print(f"Number of tie games: {ties}")
                print(f"Total # of games played is: {total_games}")  # Corrected here
                print(f"Percentage of Player wins: {win_percentage:.1f}%\n")

            elif choice == 4:
                return
            else:
                print("\nInvalid input!")
                print("Please enter an integer value between 1 and 4.\n")


if __name__ == "__main__":
    main()
