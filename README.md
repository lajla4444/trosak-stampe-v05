
# V05 – Trošak štampe

## Opis aplikacije

Aplikacija služi za obračun troškova štampe
na osnovu unesenog broja stranica.

## Pravilo obračuna

- Prvih 100 stranica: 0,20 KM po stranici.
- Svaka naredna stranica: 0,15 KM po stranici.

## Testiranje aplikacije

### Test 1 – Primjer iz zadatka

Ulaz: 150 stranica

Obračun:
100 × 0,20 + 50 × 0,15

Očekivani rezultat: 27,50 KM.

### Test 2 – Granični slučaj

Ulaz: 100 stranica

Obračun:
100 × 0,20

Očekivani rezultat: 20,00 KM.

### Nevažeći unos

Ulaz: 0 stranica

Očekivani rezultat: Poruka o grešci.

## Tehnologije

- Python
- Streamlit
