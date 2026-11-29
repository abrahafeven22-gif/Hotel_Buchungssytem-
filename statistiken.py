# US-06: Hotelübersicht und Statistiken

from datetime import datetime
from zimmer import zimmer
from speicherung import buchungen_laden


def text_zu_datum(text):
    return datetime.strptime(text, "%d.%m.%Y").date()


def zimmerart_von(zimmernummer):
    if zimmernummer in zimmer:
        return zimmer[zimmernummer]["zimmerart"]
    return None


def status_von_zimmer(buchungen, zimmernummer, datum):
    for buchung in buchungen:
        if zimmernummer in buchung["zimmer"]:
            check_in = text_zu_datum(buchung["check_in"])
            check_out = text_zu_datum(buchung["check_out"])
            if check_in <= datum < check_out:
                if buchung["status"] == "eingecheckt":
                    return "belegt"
                if buchung["status"] == "reserviert":
                    return "reserviert"
    return "frei"


def zimmer_status_fuer_datum(buchungen, datum):
    if not pruefe_zeitraum(datum, datum):
        return
    tag = text_zu_datum(datum)
    frei = []
    reserviert = []
    belegt = []
    for nummer in zimmer:
        status = status_von_zimmer(buchungen, nummer, tag)
        if status == "frei":
            frei.append(str(nummer))
        elif status == "reserviert":
            reserviert.append(str(nummer))
        else:
            belegt.append(str(nummer))
    print(f"Zimmerstatus am {datum}:")
    print(f"Frei ({len(frei)}): {', '.join(frei) or 'keine'}")
    print(f"Reserviert ({len(reserviert)}): {', '.join(reserviert) or 'keine'}")
    print(f"Belegt ({len(belegt)}): {', '.join(belegt) or 'keine'}")


def pruefe_zeitraum(von, bis):
    try:
        von_datum = text_zu_datum(von)
        bis_datum = text_zu_datum(bis)
    except ValueError:
        print("Fehler: Ungültiges Datum. Bitte im Format TT.MM.JJJJ eingeben.")
        return False
    if bis_datum < von_datum:
        print("Fehler: Das Bis-Datum liegt vor dem Von-Datum.")
        return False
    return True


def buchungsanzahl_und_wert(buchungen, von, bis):
    if not pruefe_zeitraum(von, bis):
        return
    von_datum = text_zu_datum(von)
    bis_datum = text_zu_datum(bis)
    anzahl = 0
    wert = 0.00
    for buchung in buchungen:
        check_in = text_zu_datum(buchung["check_in"])
        if buchung["status"] != "storniert" and von_datum <= check_in <= bis_datum:
            anzahl += 1
            wert += buchung["gesamtpreis"]
    print(f"Anzahl aktiver Buchungen: {anzahl}")
    print(f"Buchungswert CHF: {wert:.2f}")


def meistgebuchte_zimmerart(buchungen, von, bis):
    if not pruefe_zeitraum(von, bis):
        return
    von_datum = text_zu_datum(von)
    bis_datum = text_zu_datum(bis)
    zaehler = {}
    for buchung in buchungen:
        check_in = text_zu_datum(buchung["check_in"])
        if buchung["status"] != "storniert" and von_datum <= check_in <= bis_datum:
            for nummer in buchung["zimmer"]:
                art = zimmerart_von(nummer)
                if art in zaehler:
                    zaehler[art] += 1
                else:
                    zaehler[art] = 1
    if len(zaehler) == 0:
        print("Meistgebuchte Zimmerart: keine Buchungen im Zeitraum")
        return
    hoechste_anzahl = max(zaehler.values())
    meistgebuchte = []
    for art in zaehler:
        if zaehler[art] == hoechste_anzahl:
            meistgebuchte.append(art)
    print(f"Meistgebuchte Zimmerart: {', '.join(meistgebuchte)} (Anzahl gebuchte Zimmer: {hoechste_anzahl})")


def hotel_statistiken():
    while True:
        buchungen = buchungen_laden()
        print("\n=== Hotelstatistiken ===")
        print("1. Zimmerstatus an einem Datum")
        print("2. Anzahl Buchungen und Buchungswert im Zeitraum")
        print("3. Meistgebuchte Zimmerart im Zeitraum")
        print("0. Zurück")
        wahl = input("Auswahl: ")
        if wahl == "1":
            datum = input("Datum (TT.MM.JJJJ): ")
            zimmer_status_fuer_datum(buchungen, datum)
        elif wahl == "2":
            von = input("Von (TT.MM.JJJJ): ")
            bis = input("Bis (TT.MM.JJJJ): ")
            buchungsanzahl_und_wert(buchungen, von, bis)
        elif wahl == "3":
            von = input("Von (TT.MM.JJJJ): ")
            bis = input("Bis (TT.MM.JJJJ): ")
            meistgebuchte_zimmerart(buchungen, von, bis)
        elif wahl == "0":
            break
        else:
            print("Ungültige Auswahl. Bitte 0, 1, 2 oder 3 wählen.")


if __name__ == "__main__":
    hotel_statistiken()