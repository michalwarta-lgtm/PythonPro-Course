cash = float(input("Podaj kwotę w PLN : "))
rate = 4.0 

if cash >= 0:
    print("Wartosc nie moze byc ujemna")

print(f"Twoja kwota w $ wynosi: {cash/rate}")