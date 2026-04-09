# Wstęp do parku rozrywki:
# Utwórz plik task10_access.py .
# Zasada: wpuszczane są dzieci o wzroście od 120 cm I z osobą dorosłą, LUB młodzież o wzroście od 160 cm.
# Zapytaj o wzrost i czy jest opiekun ( "tak" / "nie" ).
# Używając and i or , określ, czy można wpuścić gościa, i wyświetl True lub False

height = int(input("Podaj wzrost w cm: "))
has_guardian = input("Czy jest z Tobą osoba dorosła? (tak/nie)").lower().strip()

with_adult = has_guardian == "tak"

can_enter = (height >= 120 and with_adult) or (height >= 160)

if can_enter:
    print("Zapraszamy!")
else:
    print("Niestety, nie możesz wejść.")
 
