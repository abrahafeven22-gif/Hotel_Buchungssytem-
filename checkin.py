from datetime import datetime, time
from statistiken import text_zu_datum
from speicherung import buchungen_laden, buchungen_speichern

CHECKIN_AB = time(15, 0)  # Check-in ab 15:00 Uhr
CHECKOUT_BIS = time(11, 0)  # Check-out bis 11:00 Uhr

def suche_nach_nummer(buchungen, nummer):
    for buchung in buchungen:
        if buchung["nummer"] == nummer.strip().upper():
            return buchung
    return None

def einchecken(buchung, datum, uhrzeit):
    if buchung["status"] != "reserviert":
        print(f"Check-in nicht möglich: Die Buchung hat den Status '{buchung['status']}'.")
        return False
    if datum != text_zu_datum(buchung["check_in"]):
        print(f"Check-in nicht möglich: Der Anreisetag ist der {buchung['check_in']}.")
        return False
    if uhrzeit < CHECKIN_AB:
        print("Hinweis: Check-in ist erst ab 15:00 möglich")
        return False
    buchung["status"] = "eingecheckt"
    print(f"Buchung {buchung['nummer']} ist jetzt eingecheckt.")
    return True


def auschecken(buchung,uhrzeit):
    if buchung["status"] == "abgeschlossen":
        print(f"Check-out nicht möglich: Der Aufenthalt ist bereits abgeschlossen.")
        return False
    if buchung["status"] != "eingecheckt":
        print(f"Check-out ist nicht möglich: Die Buchung hat den Status '{buchung['status']}'.")
        return False
    if uhrzeit > CHECKOUT_BIS:
        print("Hinweis: Der reguläre Check-out ist bis 11:00 Uhr. Verspäteter Check-out wird erfasst.")
    buchung["status"] = "abgeschlossen"
    print(f"Buchung {buchung['nummer']} ist jetzt abgeschlossen.")
    return True


def checkin_checkout():
    while True:
        print("\n=== Check-in / Check-out ===")
        print("1. Gast einchecken")
        print("2. Gast auschecken")
        print("0. Zurück")
        wahl = input("Auswahl: ")
        if wahl == "0":
            break
        if wahl != "1" and wahl != "2":
            print("Ungültige Auswahl. Bitte 0, 1 oder 2 wählen.")
            continue
        buchungen = buchungen_laden()
        nummer = input("Buchungsnummer: ")
        buchung = suche_nach_nummer(buchungen, nummer)
        if buchung is None:
            print("Keine Buchung gefunden.")
            continue
        jetzt = datetime.now()
        if wahl == "1":
            erfolgreich = einchecken(buchung, jetzt.date(), jetzt.time())
        else:
            erfolgreich = auschecken(buchung, jetzt.time())
        if erfolgreich:
            buchungen_speichern(buchungen)
            print("Der neue Status wurde gespeichert.")


if __name__ == "__main__":
    checkin_checkout()