# Utwórz plik task9_calculator.py .
# Poproś o dwie liczby i znak ( + , - , * , / ).
# Wykonaj operację i wyświetl wynik.
# Użyj if/elif/else

number_1 = float(input("Podaj 1 liczbę: "))
number_2 = float(input("Podaj 2 liczbę: "))

sign = input( "+ | - | *  | / " )

if sign == "+" :
    print(number_1+number_2)
elif sign == "-" :
    print(number_1-number_2)
elif sign == "*" :
    print(number_1*number_2)
elif sign == "/" :
    #sprawdzamy czy nie dzielimy przez 0
    if number_2 == 0:
        print("Nie dzielimy przez zero !")
    else:
        print(f"Wynik: {number_1 / number_2}")
else:
    print("Błąd: Nieznany wynik operacji!")