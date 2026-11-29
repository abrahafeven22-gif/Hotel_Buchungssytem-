from datetime import time
from statistiken import text_zu_datum

CHECKIN_AB = time(15, 0)  # Check-in ab 15:00 Uhr
CHECKOUT_BIS = time(11, 0)  # Check-out bis 11:00 Uhr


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