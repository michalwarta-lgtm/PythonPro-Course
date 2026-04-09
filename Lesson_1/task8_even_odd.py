    # Utwórz plik task8_even_odd.py .
# Poproś o liczbę całkowitą i sprawdź, czy jest parzysta.
# Wskazówka: operator % 2

number = int(input(" Podaj liczbę całkowitą: "))

if number% 2 == 0:
    print(f"Liczba {number} jest parzysta")
else:
    print(f"Liczba {number} jest nieparzysta")