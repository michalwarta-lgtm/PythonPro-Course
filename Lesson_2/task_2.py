# Interaktywny dialog: Napisz program, który zapyta użytkownika o jego imię, wiek i miasto
# zamieszkania. Następnie wyświetl podsumowanie w jednej linijce, np.: "A więc, masz на
# imię [Imię], masz [Wiek] lat i mieszkasz w mieście [Miasto]."
# przchowaj odpowiedzi w w słowniku
# wypełnij danymi ze słownika zdanie


# name = input("Jak masz na imie? ")
# age = int(input("Ile masz lat? "))
# city = input("Skąd jesteś? ")

# print(f"A więc jesteś {name.title()}, masz {age} i mieszkasz w mieście {city.title()} .")

#krok 1: pytamy o imie i zapusjuemy do slownika
#krok 2: pytamy o wiek i zapusjuemy do slownika
#krok 3: pytamy o miasto i zapusjuemy do slownika

def pobierz_uzytkownika()-> dict:
    dane_uzytkownika = {} #klucz #wartość

    for informacja in ('imię ', 'wiek ', 'miasto '):
        dane_uzytkownika[informacja] = input("wprowadź " +informacja+": ")
    
    return(dane_uzytkownika)
    
# pytamy uzytkownika o ilosc uzytkownikow do wprowadzenia
# w petli pytamy o kolejnych uzytkownikow
# slowniki sa przychowywane w liscie

# stworzenie pustej listy
# pobierz ilosc uzytkownikow
# petla for iterujemy po range

users = []
liczba_uzytkownikow = int(input('Podaj liczbe uzytkownikow: '))
if liczba_uzytkownikow <= 0:
    print("Liczba musi byc wieksza od 0")
else:
    while liczba_uzytkownikow !=0 :
        user = pobierz_uzytkownika()
        users.append(user)
        liczba_uzytkownikow = liczba_uzytkownikow-1
            
