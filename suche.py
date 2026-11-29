# US-08: Buchungen suchen und anzeigen

from speicherung import buchungen_laden


def buchung_anzeigen(buchung):
    zimmer_texte = []
    for nummer in buchung["zimmer"]:
        zimmer_texte.append(str(nummer))
    print(f"Buchung {buchung['nummer']}")
    print(f"  Gast: {buchung['gast_name']}")
    print(f"  Personen: {buchung['personen']}")
    print(f"  Zimmer: {', '.join(zimmer_texte)}")
    print(f"  Check-in: {buchung['check_in']}, Check-out: {buchung['check_out']}")
    print(f"  Status: {buchung['status']}")
    print(f"  Gesamtpreis: CHF {buchung['gesamtpreis']:.2f}")


def suche_nach_nummer(buchungen, nummer):
    for buchung in buchungen:
        if buchung["nummer"] == nummer.upper():
            return buchung
    return None


def nummer_suche_und_anzeigen(buchungen, nummer):
    buchung = suche_nach_nummer(buchungen, nummer)
    if buchung is None:
        print("Keine Buchung gefunden.")
    else:
        buchung_anzeigen(buchung)


def suche_nach_nachname(buchungen, nachname):
    treffer = []
    for buchung in buchungen:
        teile = buchung["gast_name"].split()
        if len(teile) > 0 and teile[-1].lower() == nachname.lower():
            treffer.append(buchung)
    return treffer


def nachname_suche_und_anzeigen(buchungen, nachname):
    treffer = suche_nach_nachname(buchungen, nachname)
    if len(treffer) == 0:
        print("Keine Buchung gefunden.")
    else:
        print(f"{len(treffer)} Buchung(en) gefunden:")
        for buchung in treffer:
            buchung_anzeigen(buchung)


def buchungen_suchen():
    print("=== Buchungssuche ===")
    while True:
        buchungen = buchungen_laden()
        print("\nSuchoptionen:")
        print("1. Nach Buchungsnummer suchen")
        print("2. Nach Nachname suchen")
        print("0. Zurück")
        wahl = input("Auswahl: ")
        if wahl == "1":
            nummer = input("Buchungsnummer: ")
            nummer_suche_und_anzeigen(buchungen, nummer)
        elif wahl == "2":
            nachname = input("Nachname: ")
            nachname_suche_und_anzeigen(buchungen, nachname)
        elif wahl == "0":
            break
        else:
            print("Ungültige Auswahl. Bitte 0, 1 oder 2 wählen.")


if __name__ == "__main__":
    buchungen_suchen()