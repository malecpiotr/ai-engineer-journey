"""Tydzień 1 — clean_data.py (szkielet do uzupełnienia).

Uruchomienie:
    python clean_data.py

Wejście:  data/raw/sales.csv
Wyjście:  data/clean/sales_clean.csv + raport w terminalu

Twoje zadanie: uzupełnij funkcje load_data(), clean_data() i summarize()
tak, żeby skrypt robił to, co opisano w Tydzień 1 — Python i Git.
Nie ma tu gotowego rozwiązania — to celowo: czyszczenie danych
masz napisać sam. Podpowiedzi są w docstringach i komentarzach TODO.
"""

from pathlib import Path

import pandas as pd

RAW_PATH = Path("data/raw/sales.csv")
CLEAN_PATH = Path("data/clean/sales_clean.csv")


def load_data(path: Path = RAW_PATH) -> pd.DataFrame:
    """Wczytaj brudny CSV do DataFrame i zwróć go.

    TODO: użyj pd.read_csv(path).
    Wskazówka: po wczytaniu wypisz df.shape i df.dtypes,
    żeby zobaczyć, co pandas zrobił z datami i liczbami.
    """
    # TODO: wczytaj plik i zwróć DataFrame
    raise NotImplementedError("Uzupełnij load_data()")


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Wyczyść dane i zwróć czysty DataFrame.

    Do zrobienia (w tej kolejności):
    1. Usuń duplikaty — całe wiersze, które powtarzają się w całości.
    2. Ujednolić kategorie: usuń zbędne spacje i sprowadź do jednej
       formy zapisu, np. "Elektronika" zamiast " elektronika" / "ELEKTRONIKA".
       To samo z nazwami produktów, jeśli mają zbędne spacje.
    3. Ujednolić daty w kolumnie order_date: w pliku są dwa formaty
       (2026-11-02 i 03.11.2026). Zamień je na datetime.
    4. Obsłuż braki: w quantity, unit_price i customer_id są puste pola.
       Zdecyduj świadomie, co z nimi zrobić (usunąć wiersz? uzupełnić?
       zostawić?) i zapisz decyzję w komentarzu — to jest dokładnie
       ten wybór, który w BI robisz na co dzień.
    5. Popraw typy: quantity ma być liczbą całkowitą,
       unit_price liczbą, order_date datą.
    """
    # TODO: zaimplementuj czyszczenie krok po kroku
    raise NotImplementedError("Uzupełnij clean_data()")


def summarize(df_before: pd.DataFrame, df_after: pd.DataFrame) -> None:
    """Wypisz krótki raport: co się zmieniło po czyszczeniu.

    Raport ma zawierać co najmniej:
    - liczbę wierszy przed i po czyszczeniu,
    - liczbę usuniętych duplikatów,
    - sumę lub średnią dla jednej kolumny liczbowej
      (np. łączną wartość sprzedaży: quantity * unit_price).

    TODO: policz te liczby z df_before i df_after i wypisz je print().
    """
    # TODO: policz statystyki i wypisz raport
    raise NotImplementedError("Uzupełnij summarize()")


def main() -> None:
    df_raw = load_data()
    rows_before = len(df_raw)

    df_clean = clean_data(df_raw)

    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    df_clean.to_csv(CLEAN_PATH, index=False)

    summarize(df_raw, df_clean)
    print(f"\nZapisano czysty plik: {CLEAN_PATH} ({len(df_clean)} wierszy, było {rows_before})")


if __name__ == "__main__":
    main()
