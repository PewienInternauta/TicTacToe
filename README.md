# <span style="text-decoration: underline">Tic-Tac-Toe</span>
## Założenia projektu:
Należy stworzyć program umożliwiający rozegranie partii w kółko i krzyżyk na sterydach między człowiekiem a graczem komputerowym. Należy stworzyć co najmniej dwa rodzaje graczy komputerowych:
1. Wybierający w każdej turze losowo jeden z możliwych do wykonania ruchów.
2. Wybierający w każdej turze najlepszy ruch według pewnych prostych kryteriów

---

## Zasady gry:
W poszczególnych sektorach planszy do gry w kółko i krzyżyk znajdują się mniejsze plansze. Gdy gracz w jednej z mniejszych plansz postawi znak na np. środkowym polu, następny gracz musi wykonać swój ruch w środkowym sektorze. Jeżeli w danym sektorze nie ma dostępnych ruchów (jest on wygrany, bądź wszystkie pola są już zajęte) gracz może wybrać dowolne pole z dowolnego sektora. Grę zwycięża osoba która przejmie trzy sektory w jednej lini (tak jak w zwykłym kółko i krzyżyk).

---

## Setup rozgrywki:
Grę uruchamia się poprzez plik main.py, wszelkie ustawienia wybierane są za pomocą terminala po uruchomieniu. 

Głównym obiektem programu jest instacja klasy *Game* w funkcji *main()* (main.py) która przy inicjalizacji przygotowuje rozgrywkę do gry. Przez terminal, prosi gracza o podanie swojego imienia, oraz wybranie sobie przeciwnika (dostępne opcje to: inny gracz, bot średni, bot losowy)

---

## Struktura projektu:
<span style="text-decoration: underline">*TileState*</span> - Prosta klasa stanowiąca podstawę planszy. Posiada atrybut *state* pierwotnie ustawiony na *None*, i funkcję *setState()* zmieniającą stan na *True* lub *False* o ile stan nie został wcześniej zmieniony

<span style="text-decoration: underline">*TicTacToe*</span> - plansza do gry, implementuje *TileState*, posiada dwie listy, jedna (domyślnie) dziewięcio-elementowa zawiera pola planszy instancji *TileState* (w przypadku planszy zewnętrznej będą to także obiekty klasy *TicTacToe*), i druga zawierająca jedynie pola których stan można zmienić (jeżeli lista ta jest pusta przyjmuje się że stan obiektu nie może już ulec już zmianie). Dodatkowo rozwija *setState()* klasy bazowej o funkcjonalność sięgania do wewnętrznych obiektów instancji *TileState* za pomocą ich indexów. Przy wywoływaniu tej metody automatycznie aktualizowana jest lista dostępnych ruchów, oraz dokonywany jest test czy nie wyłonił się zwycięsca, jeśli tak - zmienia się stan obiektu, i czyszczona jest lista ruchów.

<span style="text-decoration: underline">*Player*</span> - interfejs dla klas *AI* oraz *TerminalInterface*, posiada atrybuty: *board* - plansza na której gra, *name*, *value* - unikalna wartość *True* lub *False* którą przypisuje poszczególnym polom, *exit* - flaga do poddawania rozgrywki, oraz deklarację metody *chooseMove()* zwracającą listę indeksów

<span style="text-decoration: underline">*TerminalInteface*</span> - implementuje klasę *Player*, stanowi interfejs gracza w terminalu - wykonuje metodę *chooseMove()* rysującą planszę i pobierającą od użytkownika wartości (domyślnie 1-9) od których odejmowane jest 1 - są to indeksy wybranego przez gracza pola

<span style="text-decoration: underline">*AI*</span> - implementuje *Player*, posiada zmienną difficulty ustawianą przy tworzeniu obiektu na podstawie której wybierane są ruchy (sposób wyboru opisany niżej)

<span style="text-decoration: underline">*Game*</span> - implementuje *TileState*, przy tworzeniu ustawia rozgrywkę (na podstawie inputu z terminala tworzy planszę i graczy), zawiera pętlę rozgrywki

---

## Boty:
Klasa *AI* posiada zmienną difficulty która określa metodę generowania ruchu:  
0 - ruchy są losowe  
1 - wykonywana jest funkcja *_bestMove()*, sprawdza ona czy możliwy jest ruch zapewniający zwycięstwo w danym sektorze 
jeśli tak, sprawdza czy zapewni on całkowite zwycięstwo, 
- jeśli tak, wykonuje go i wygrywa grę,
- jeśli nie, sprawdza czy ma możliwość zablokowania całkowitego zwycięstwa przeciwnikowi,
  - jeśli tak, wykonuje ten ruch,
  - jeśli nie, sprawdza który spośród wygrywających sektor ruchów jest najlepszy (nie wyśle przeciwnika do sektora w którym może on wygrać) i go wykonuje  

Następnie jeżeli AI nie ma możliwości zapewnić sobie zwycięstwa w żadnym z sektorów, sprawdza czy ma możliwość zablokowania przeciwnika w którymś z nich. Jeśli tak ponownie sprawdza który ruch nie doprowadzi przeciwnika do zwycięstwa w innym sektorze.  
Jeżeli nie istnieje żaden ruch który osiąga zwycięstwo lub blokuje przeciwnika, generowany jest losowy ruch.

---

## Testowanie funkcjonalności:
72 testy jednostkowe służą przedewszystkim do testowania poprawnego działania klas (ustawianie stanów, błędy przy złych danych, automatyczne sprawdzanie zwycięscy, aktualizacja listy ruchów itd), niektóre z nich jednak jak np. rysowanie mapy testowane są "ręcznie" po uruchomieniu main.py.
1. Uruchom main.py
2. Po komunikacie *What's your name? * należy wpisać cokolwiek
3. Wyświetli się komunikat *Select Player2:* wraz z opcjami, należy wpisać:
   - 0 do testowania bota losowego
   - 1 do testowania bota średniego
4. Następnie pokaże się plansza - gra trwa - należy podawać pojedynczo wartości od 1-9 (domyślnie) dla segmentu (o ile nie ma przymusu gry w jakimś konkretnym) i pola
5. Program można zakończyć wcześniej poprzez wpisanie exit przy wyborze indeksu

Miłego testowania :)