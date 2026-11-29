from buchung_aendern import *


def tests_ausfuehren():
    print("Test 1: Kapazität von Zimmer 200 und 400")
    print(kapazitaet_von([200, 400]))  # Erwartet: 6

    buchung = {"nummer": "B0003", "erwachsene": 2, "kinder": 0, "personen": 2, "zimmer": [200], "naechte": 3}

    print("Test 2: 2 Erwachsene + 1 Kind in Doppelzimmer")
    print(personen_aendern(buchung, 2, 1))  # Erwartet: nicht möglich, nur Platz für 2
    print("personen jetzt", buchung["personen"])  # Erwartet: 2 (unverändert)

    print("Test 3: 1 Erwachsener + 1 Kind in Doppelzimmer")
    print(personen_aendern(buchung, 1, 1))  # Erwartet: geändert auf 2
    print("erwachsene jetzt", buchung["erwachsene"], "kinder jetzt", buchung["kinder"])  # Erwartet: 1 und 1

    print("Test 4: 0 Erwachsene")
    print(personen_aendern(buchung, 0, 2))  # Erwartet: ungültig

    familie = {"nummer": "B0004", "erwachsene": 2, "kinder": 0, "personen": 2, "zimmer": [400], "naechte": 2}
    print("Test 5: 2 Erwachsene + 2 Kinder im Familienzimmer")
    print(personen_aendern(familie, 2, 2))  # Erwartet: geändert auf 4


tests_ausfuehren()