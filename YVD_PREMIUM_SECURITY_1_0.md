# YVD PREMIUM SECURITY 1.0 — migracja hybrydowa

## Stan obecny
Aplikacja weryfikuje offline licencje Ed25519 przy użyciu dotychczasowego klucza publicznego. Generator akceptuje odpowiadający mu klucz prywatny. Istniejące licencje nie wymagają migracji danych.

## Zasady bezpieczeństwa
- Nigdy nie commituj prywatnego pliku PEM.
- Nie umieszczaj PEM w EXE klienta, GitHub Actions ani logach.
- Nie usuwaj starego klucza publicznego: jest potrzebny do weryfikacji dotychczasowych licencji.
- Nowy klucz publiczny można dodać do aplikacji dopiero po jego lokalnym wygenerowaniu i niezależnym sprawdzeniu.
- Nowa para kluczy nie unieważnia automatycznie starych licencji; aplikacja musi ufać obu kluczom.

## Utworzenie nowego klucza
Uruchom lokalnie z katalogu repozytorium:

    python tools/generate_owner_key.py --private-key "$env:USERPROFILE\YVD-PRIVATE\owner-v2.pem"

Skrypt odmówi nadpisania istniejącego pliku. Zachowaj PEM w bezpiecznym miejscu i wykonaj zaszyfrowaną kopię zapasową. Klucz publiczny Base64 wyświetlony w terminalu nie jest tajny.

## Ograniczenie tego etapu
Ten PR naprawia istniejący generator, dodaje lokalne tworzenie nowej pary i dokumentuje procedurę. Nowy klucz nie zostanie jeszcze zaakceptowany do podpisywania ani przez aplikację, dopóki jego klucz publiczny nie zostanie jawnie dodany do listy zaufanych kluczy. Nie ma automatycznej rotacji ani unieważniania.

## Kontrola przed wydaniem
1. Uruchom testy projektu.
2. Wygeneruj testowy kod dotychczasowym kluczem i sprawdź go w aplikacji.
3. Sprawdź, że plik PEM nie występuje w artefaktach builda.
4. Dopiero po dodaniu nowego klucza publicznego przetestuj podpis nowym PEM.
5. Nie publikuj wydania, jeśli którakolwiek kontrola nie przejdzie.
