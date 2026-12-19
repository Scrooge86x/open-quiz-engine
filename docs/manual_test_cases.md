# Przypadki testowe manualne

Dokument zawiera zestaw przypadków testowych do ręcznej weryfikacji aplikacji Open Quiz Engine.

## Uruchomienie aplikacji

Polecenia uruchamiane z katalogu głównego repozytorium (na podstawie `README.md`):

1. Utwórz środowisko wirtualne:
   ```powershell
   python -m venv .venv
   ```
2. Aktywuj środowisko wirtualne:
   - Windows (PowerShell):
     ```powershell
     .venv\Scripts\activate
     ```
   - macOS / Linux:
     ```bash
     source .venv/bin/activate
     ```
3. Zainstaluj zależności:
   ```powershell
   pip install -r requirements.txt -r requirements-dev.txt
   ```
4. Uruchom serwer:
   ```powershell
   uvicorn src.main:app --reload
   ```
5. Otwórz aplikację w przeglądarce pod adresem: http://127.0.0.1:8000/

**Uwaga:** Utworzenie quizu wymaga połączenia z internetem, ponieważ pytania są pobierane z serwisu Open Trivia DB. Serwis nakłada limit jednego zapytania na 5 sekund z jednego adresu IP – między kolejnymi utworzeniami quizów należy odczekać co najmniej 5 sekund.

## Procedura przygotowawcza: quiz ze znanymi odpowiedziami (Quiz-A)

Poniższą procedurę należy wykonać jednorazowo przed uruchomieniem przypadków testowych korzystających z Quiz-A (`TC004`–`TC009`). Pytania oraz kolejność odpowiedzi w raz utworzonym quizie są zapisywane w lokalnej bazie danych i nie ulegają zmianie.

1. Otwórz stronę główną http://127.0.0.1:8000/.
2. W polu `"Number of questions"` wpisz `3`, pole `"Difficulty"` pozostaw jako `"Any"` i kliknij przycisk `"Create quiz"`.
3. Na stronie quizu zanotuj pełny adres URL strony (np. `http://127.0.0.1:8000/quiz.html?id=...`) jako **Quiz-A**.
4. W polu `"Your nick"` wpisz `Prep` i kliknij przycisk `"Start"`.
5. Dla każdego z 3 pytań kliknij pierwszą opcję odpowiedzi i zapisz treść poprawnej odpowiedzi:
   - jeżeli pojawi się komunikat `"Correct!"`, poprawną odpowiedzią jest kliknięta opcja,
   - jeżeli pojawi się komunikat `"Wrong. Correct answer: X"`, poprawną odpowiedzią jest `X`.
6. Przejdź do następnego pytania przyciskiem `"Next"`, a po ostatnim kliknij `"See result"`.
7. Zachowaj zanotowany adres URL Quiz-A oraz listę 3 poprawnych odpowiedzi (będą używane w kolejnych przypadkach testowych).

---

## Przypadki testowe

### TC001

| **ID** | TC001 |
|---|---|
| **Tytuł** | Utworzenie quizu z ustawieniami domyślnymi |
| **Warunki początkowe** | Aplikacja jest uruchomiona i dostępna pod adresem http://127.0.0.1:8000/. Komputer ma połączenie z internetem. Od ostatniego utworzenia quizu minęło co najmniej 5 sekund. |
| **Kroki testowe** | 1. Otwórz stronę główną http://127.0.0.1:8000/.<br>2. Pozostaw domyślną wartość `10` w polu `"Number of questions"` oraz `"Any"` w polu `"Difficulty"`.<br>3. Kliknij przycisk `"Create quiz"`. |
| **Oczekiwany rezultat** | Następuje przekierowanie na stronę `quiz.html?id=...`. Na stronie z nagłówkiem `"Quiz Details"` w sekcji informacji widnieje `"Questions:"` z wartością `10` oraz `"Difficulty:"` z wartością `"Any"`. Pole udostępniania w sekcji `"Share this quiz"` zawiera pełny adres URL bieżącej strony. |

### TC002

| **ID** | TC002 |
|---|---|
| **Tytuł** | Utworzenie quizu z poziomem trudności i 5 pytaniami |
| **Warunki początkowe** | Aplikacja jest uruchomiona i dostępna pod adresem http://127.0.0.1:8000/. Komputer ma połączenie z internetem. Od ostatniego utworzenia quizu minęło co najmniej 5 sekund. |
| **Kroki testowe** | 1. Otwórz stronę główną http://127.0.0.1:8000/.<br>2. W polu `"Number of questions"` wpisz `5`.<br>3. W polu `"Difficulty"` wybierz `"Easy"`.<br>4. Kliknij przycisk `"Create quiz"`. |
| **Oczekiwany rezultat** | Następuje przekierowanie na stronę `quiz.html?id=...`. Strona quizu wyświetla `"Questions:"` z wartością `5` oraz `"Difficulty:"` z wartością `"Easy"`. |

### TC003

| **ID** | TC003 |
|---|---|
| **Tytuł** | Liczba pytań powyżej limitu |
| **Warunki początkowe** | Aplikacja jest uruchomiona i otwarta strona główna http://127.0.0.1:8000/. |
| **Kroki testowe** | 1. W polu `"Number of questions"` wpisz `21`.<br>2. Kliknij przycisk `"Create quiz"`. |
| **Oczekiwany rezultat** | Formularz nie zostaje wysłany (działa walidacja przeglądarki dla atrybutu `max="20"`). Użytkownik pozostaje na stronie głównej http://127.0.0.1:8000/, żaden quiz nie zostaje utworzony. |

### TC004

| **ID** | TC004 |
|---|---|
| **Tytuł** | Start gry z pustym nickiem |
| **Warunki początkowe** | Aplikacja jest uruchomiona. Istnieje przygotowany wcześniej Quiz-A. |
| **Kroki testowe** | 1. Otwórz adres URL Quiz-A.<br>2. W polu `"Your nick"` wpisz same spacje (np. `"   "`).<br>3. Kliknij przycisk `"Start"`. |
| **Oczekiwany rezultat** | Pod formularzem wyświetla się czerwona ramka błędu z komunikatem dotyczącym nicku (z API: `"Nick length must be between 1 and 30 characters."`). Nie następuje przekierowanie na stronę gry. |

### TC005

| **ID** | TC005 |
|---|---|
| **Tytuł** | Poprawna odpowiedź |
| **Warunki początkowe** | Aplikacja jest uruchomiona. Istnieje przygotowany Quiz-A oraz znana jest poprawna odpowiedź na pytanie 1. |
| **Kroki testowe** | 1. Otwórz adres URL Quiz-A.<br>2. W polu `"Your nick"` wpisz `Tester` i kliknij przycisk `"Start"`.<br>3. Na stronie pytania 1 kliknij znaną poprawną opcję odpowiedzi. |
| **Oczekiwany rezultat** | Wyświetla się komunikat `"Correct!"`, kliknięta opcja zostaje podświetlona jako poprawna (zielona), wszystkie opcje są zablokowane i widoczny jest przycisk `"Next"`. |

### TC006

| **ID** | TC006 |
|---|---|
| **Tytuł** | Błędna odpowiedź |
| **Warunki początkowe** | Aplikacja jest uruchomiona. Istnieje przygotowany Quiz-A oraz znana jest poprawna odpowiedź na pytanie 1. |
| **Kroki testowe** | 1. Otwórz adres URL Quiz-A.<br>2. W polu `"Your nick"` wpisz `WrongTester` i kliknij przycisk `"Start"`.<br>3. Na stronie pytania 1 kliknij znaną błędną opcję odpowiedzi. |
| **Oczekiwany rezultat** | Wyświetla się komunikat `"Wrong. Correct answer: <text>"`, gdzie `<text>` to rzeczywista treść poprawnej odpowiedzi. Kliknięta opcja zostaje oznaczona jako błędna (czerwona), a poprawna opcja jako poprawna (zielona). Widoczny jest przycisk `"Next"`. |

### TC007

| **ID** | TC007 |
|---|---|
| **Tytuł** | Przejście całego quizu |
| **Warunki początkowe** | Aplikacja jest uruchomiona. Istnieje przygotowany Quiz-A (3 pytania). |
| **Kroki testowe** | 1. Otwórz adres URL Quiz-A.<br>2. W polu `"Your nick"` wpisz `Full` i kliknij przycisk `"Start"`.<br>3. Na pytaniu 1 wybierz dowolną opcję i kliknij `"Next"`.<br>4. Na pytaniu 2 wybierz dowolną opcję i kliknij `"Next"`.<br>5. Na pytaniu 3 wybierz dowolną opcję.<br>6. Sprawdź etykietę przycisku po odpowiedzi na pytanie 3 i kliknij go. |
| **Oczekiwany rezultat** | Po odpowiedzi na pytanie 3 przycisk ma etykietę `"See result"`. Po jego kliknięciu otwiera się strona wyniku `"Quiz Result"`, na której widoczne są: nick `Full` (`"Nick:"`), wynik w formacie `"X / 3"` (`"Score:"`), czas ukończenia (`"Time:"`) oraz tabela rankingowa `"Leaderboard"`. |

### TC008

| **ID** | TC008 |
|---|---|
| **Tytuł** | Dwóch graczy rozwiązuje ten sam quiz |
| **Warunki początkowe** | Aplikacja jest uruchomiona. Istnieje przygotowany Quiz-A oraz znane są wszystkie 3 poprawne odpowiedzi. |
| **Kroki testowe** | 1. W pierwszej karcie przeglądarki otwórz adres URL Quiz-A, wpisz nick `Alice` w polu `"Your nick"` i kliknij `"Start"`.<br>2. W drugiej karcie przeglądarki otwórz adres URL Quiz-A, wpisz nick `Bob` w polu `"Your nick"` i kliknij `"Start"`.<br>3. W pierwszej karcie (`Alice`) odpowiedz poprawnie na wszystkie 3 pytania i kliknij `"See result"`.<br>4. W drugiej karcie (`Bob`) odpowiedz błędnie na wszystkie 3 pytania i kliknij `"See result"`.<br>5. Sprawdź tabelę `"Leaderboard"` (kolumny `"Rank"`, `"Nick"`, `"Score"`, `"Time"`). |
| **Oczekiwany rezultat** | Ranking jest posortowany malejąco według wyniku (`Score`). Gracz `Alice` znajduje się wyżej niż gracz `Bob`. Pozycje w kolumnie `"Rank"` są numerowane kolejno: `1`, `2`, `3`, ... Wiersze z takim samym wynikiem są uporządkowane według krótszego czasu ukończenia rosnąco. |

### TC009

| **ID** | TC009 |
|---|---|
| **Tytuł** | Odświeżenie strony w trakcie quizu |
| **Warunki początkowe** | Aplikacja jest uruchomiona. Istnieje przygotowany Quiz-A (3 pytania). |
| **Kroki testowe** | 1. Otwórz adres URL Quiz-A, wpisz nick `Refresh` w polu `"Your nick"` i kliknij `"Start"`.<br>2. Odpowiedz na pytanie 1 (dowolna opcja) i kliknij przycisk `"Next"`.<br>3. Zapamiętaj treść wyświetlanego pytania 2.<br>4. Odśwież stronę w przeglądarce (klawisz `F5`).<br>5. Kontynuuj rozwiązywanie quizu (wybierz odpowiedź na pytanie 2, kliknij `"Next"`, odpowiedz na pytanie 3, kliknij `"See result"`). |
| **Oczekiwany rezultat** | Po odświeżeniu wyświetla się `"Question 2 of 3"` z tą samą treścią pytania 2 co przed odświeżeniem. Próba przebiega dalej bez błędów aż do wyświetlenia strony wyniku. |

### TC010

| **ID** | TC010 |
|---|---|
| **Tytuł** | Utworzenie quizu bez internetu |
| **Warunki początkowe** | Aplikacja jest uruchomiona lokalnie pod adresem http://127.0.0.1:8000/. |
| **Kroki testowe** | 1. Wyłącz połączenie internetowe na komputerze (adres lokalny `127.0.0.1:8000` pozostaje dostępny).<br>2. Otwórz stronę główną http://127.0.0.1:8000/.<br>3. Kliknij przycisk `"Create quiz"`.<br>4. Sprawdź reakcję strony.<br>5. Przywróć połączenie internetowe, odczekaj co najmniej 5 sekund i ponownie kliknij `"Create quiz"`. |
| **Oczekiwany rezultat** | Gdy brak jest połączenia z internetem, w czerwonej ramce błędu pod formularzem wyświetla się czytelny komunikat błędu (z API: `"Upstream trivia service is currently unavailable."`) i nie następuje przekierowanie. Po przywróceniu połączenia i odczekaniu 5 sekund utworzenie quizu kończy się powodzeniem i przekierowaniem na `quiz.html?id=...`. |

### TC011

| **ID** | TC011 |
|---|---|
| **Tytuł** | Otwarcie linku do nieistniejącego quizu |
| **Warunki początkowe** | Aplikacja jest uruchomiona i dostępna pod adresem http://127.0.0.1:8000/. W bazie nie istnieje quiz o identyfikatorze `unknown`. |
| **Kroki testowe** | 1. Otwórz w przeglądarce adres http://127.0.0.1:8000/quiz.html?id=unknown.<br>2. Sprawdź wyświetlony komunikat oraz dostępny link.<br>3. Kliknij link `"Back to home"`. |
| **Oczekiwany rezultat** | Wyświetla się komunikat błędu zwrócony przez API (`"Quiz not found."`) oraz link `"Back to home"`. Po kliknięciu linku przeglądarka przechodzi na stronę główną http://127.0.0.1:8000/. |

### TC012

| **ID** | TC012 |
|---|---|
| **Tytuł** | Widok na telefonie i atrybucja |
| **Warunki początkowe** | Aplikacja jest uruchomiona. Istnieje Quiz-A oraz zakończona próba z wynikiem. |
| **Kroki testowe** | 1. Otwórz narzędzia deweloperskie przeglądarki i włącz tryb widoku mobilnego (szerokość `375 px`).<br>2. Otwórz stronę główną (`http://127.0.0.1:8000/`).<br>3. Otwórz stronę quizu (Quiz-A).<br>4. Rozpocznij próbę i otwórz stronę gry (`play.html?attempt=...`).<br>5. Ukończ próbę i otwórz stronę wyniku (`result.html?attempt=...`).<br>6. Na każdej z czterech stron sprawdź przewijanie poziome, szerokość przycisków opcji oraz stopkę. |
| **Oczekiwany rezultat** | Na żadnej ze stron nie występuje poziome przewijanie, przyciski opcji są czytelne i zajmują pełną szerokość kontenera. Na każdej z czterech stron widoczna jest stopka z linkiem do `https://opentdb.com` oraz tekstem `CC BY-SA 4.0`. |