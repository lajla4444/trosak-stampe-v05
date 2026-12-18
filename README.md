
# V05 – Trošak štampe

## Opis aplikacije

Aplikacija služi za obračun troškova štampe
na osnovu unesenog broja stranica.

## Pravilo obračuna

- Prvih 100 stranica košta 0,20 KM po stranici.
- Svaka naredna stranica košta 0,15 KM po stranici.

## Tehnologije

- Python
- Streamlit
- Supabase
- PostgreSQL

## Baza podataka

Za trajno čuvanje obračuna koristi se
Supabase cloud baza podataka zasnovana na PostgreSQL-u.

Naziv tabele: obracuni

Tabela sadrži sljedeće kolone:

- id – jedinstveni identifikator obračuna
- created_at – datum i vrijeme obračuna
- varijanta – oznaka varijante V05
- ulazi – uneseni podaci u JSONB formatu
- rezultati – rezultati obračuna u JSONB formatu

U tabeli se čuvaju broj stranica i izračunati
trošak štampe.

Omogućeno je Row Level Security (RLS).

## Testiranje aplikacije

### Test 1 – Redovni primjer

Ulaz: 150 stranica

Obračun:
100 × 0,20 + 50 × 0,15

Očekivani rezultat: 27,50 KM.

### Test 2 – Granični slučaj

Ulaz: 100 stranica

Obračun:
100 × 0,20

Očekivani rezultat: 20,00 KM.

### Test 3 – Nevažeći unos

Ulaz: 0 stranica

Očekivani rezultat: Poruka o grešci.
Obračun se ne sprema u bazu.

## Historija obračuna

Aplikacija prikazuje posljednjih 20 obračuna,
sortiranih od najnovijeg prema najstarijem.

Podaci se trajno čuvaju u Supabase bazi
i dostupni su nakon ponovnog otvaranja aplikacije.

## GitHub

Izvorni kod nalazi se u ovom repozitoriju.
