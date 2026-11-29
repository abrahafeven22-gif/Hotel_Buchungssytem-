# US-04: Ergänzung Personenzahl und Zusatzleistungen ändern

from zimmer import zimmer
from zusatzleistungen import zusatzleistungen_waehlen


def kapazitaet_von(zimmernummern):
    platz = 0
    for nummer in zimmernummern:
        platz += zimmer[nummer]["max_personen"]
    return platz


def personen_aendern(buchung, erwachsene, kinder):
    if erwachsene < 1 or kinder < 0:
        print("Ungültige Personenzahl: mindestens 1 erwachsene Person, Kinder nicht negativ.")
        return False
    neue_personen = erwachsene + kinder
    platz = kapazitaet_von(buchung["zimmer"])
    if neue_personen > platz:
        print(f"Änderung nicht möglich: Die gebuchten Zimmer haben nur Platz für {platz} Personen.")
        return False
    buchung["erwachsene"] = erwachsene
    buchung["kinder"] = kinder
    buchung["personen"] = neue_personen
    print(f"Die Personenzahl wurde auf {neue_personen} geändert.")
    return True


def zusatzleistungen_aendern(buchung):
    auswahl = zusatzleistungen_waehlen(buchung["personen"], buchung["naechte"])
    buchung["verpflegung"] = auswahl["verpflegung"]
    buchung["parkplatz"] = auswahl["parkplatz"]
    buchung["wlan"] = auswahl["wlan"]
    print("Die Zusatzleistungen wurden geändert.")