from checkin import *
from datetime import date, time


def tests_ausfuehren():
    buchung = {"nummer": "B0003", "check_in": "12.10.2026", "check_out": "15.10.2026", "status": "reserviert"}

    print("Test 1: Anreisetag, aber erst 14:30 Uhr")
    print(einchecken(buchung, date(2026, 10, 12), time(14, 30)))  # Erwartet: Hinweis auf Check-in ab 15:00 Uhr
    print("Test 2: 15:00 Uhr, aber falscher Tag")
    print(einchecken(buchung, date(2026, 10, 11), time(15, 0)))  # Erwartet: Hinweis auf falschen Anreisetag
    print("Test 3: Anreisetag, 15:00 Uhr")
    print(einchecken(buchung, date(2026, 10, 12), time(15, 0)))  # Erwartet: Check-in erfolgreich
    print("status jetzt", buchung["status"])  # Erwartet: "eingecheckt"
    print("Test 4: Nochmals eincheckt")
    print(einchecken(buchung, date(2026, 10, 12), time(16, 0)))  # Erwartet: Hinweis auf falschen Status

    stornierte = {"nummer": "B0004", "check_in": "13.10.2026", "check_out": "16.10.2026", "status": "storniert"}
    print("Test 5: Stornierte Buchung")
    print(einchecken(stornierte, date(2026, 10, 13), time(15, 0)))  # Erwartet: Hinweis auf falschen Status
    print("Test 6: Reservierte Buchung auschecken")
    reservierte = {"nummer": "B0005", "check_in": "20.10.2026", "check_out": "22.10.2026", "status": "reserviert"}
    print(auschecken(reservierte, time(10, 0))) # Erwartet: nicht möglich
    print("Test 7: Auschecken um 10:30 Uhr")
    print(auschecken(buchung, time (10, 30))) 
    print("status jetzt", buchung["status"])
    print("Test 8: Nochmals auschecken")
    print(auschecken(buchung, time(10, 45)))
    print("Test 9: Verspäteter Check-out um 12:00 Uhr")
    spaete = {"nummer": "B0002", "check_in": "11.10.2026", "check_out": "14.10.2026", "status": "eingecheckt"}
    print(auschecken(spaete, time(12, 0)))


              
tests_ausfuehren()