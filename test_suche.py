from suche import *

TEST_BUCHUNGEN = [
    {"nummer": "B0001", "gast_name": "Anna Müller", "personen": 1, "check_in": "10.10.2026", "check_out": "13.10.2026", "zimmer": [100], "status": "abgeschlossen", "gesamtpreis": 311.40},
    {"nummer": "B0002", "gast_name": "Peter Schmidt", "personen": 2, "check_in": "11.10.2026", "check_out": "14.10.2026", "zimmer": [200], "status": "eingecheckt", "gesamtpreis": 467.10},
    {"nummer": "B0003", "gast_name": "Laura Meier", "personen": 4, "check_in": "12.10.2026", "check_out": "15.10.2026", "zimmer": [300, 301], "status": "reserviert", "gesamtpreis": 934.20},
    {"nummer": "B0005", "gast_name": "Thomas Müller", "personen": 2, "check_in": "20.10.2026", "check_out": "22.10.2026", "zimmer": [205], "status": "reserviert", "gesamtpreis": 311.40},
]


def tests_ausfuehren():
    print("Test: B0003")
    nummer_suche_und_anzeigen(TEST_BUCHUNGEN, "B0003")
    print("Test: b0003 (klein geschrieben)")
    nummer_suche_und_anzeigen(TEST_BUCHUNGEN, "b0003")
    print("Test: B9999 (gibt es nicht)")
    nummer_suche_und_anzeigen(TEST_BUCHUNGEN, "B9999")
    print("Test: Müller")
    nachname_suche_und_anzeigen(TEST_BUCHUNGEN, "Müller")
    print("Test: meier (klein geschrieben)")
    nachname_suche_und_anzeigen(TEST_BUCHUNGEN, "meier")
    print("Test: Anna (Vorname, soll nichts finden)")
    nachname_suche_und_anzeigen(TEST_BUCHUNGEN, "Anna")
    print("Test: Huber (gibt es nicht)")
    nachname_suche_und_anzeigen(TEST_BUCHUNGEN, "Huber")


tests_ausfuehren()
