from statistiken import *

TEST_BUCHUNGEN = [
    {"nummer": "B0001", "gast_name": "Anna Müller", "personen": 1, "check_in": "10.10.2026", "check_out": "13.10.2026", "zimmer": [100], "status": "abgeschlossen", "gesamtpreis": 311.40},
    {"nummer": "B0002", "gast_name": "Peter Schmidt", "personen": 2, "check_in": "11.10.2026", "check_out": "14.10.2026", "zimmer": [200], "status": "eingecheckt", "gesamtpreis": 467.10},
    {"nummer": "B0003", "gast_name": "Laura Meier", "personen": 4, "check_in": "12.10.2026", "check_out": "15.10.2026", "zimmer": [300, 301], "status": "reserviert", "gesamtpreis": 934.20},
    {"nummer": "B0004", "gast_name": "Marco Schneider", "personen": 4, "check_in": "13.10.2026", "check_out": "16.10.2026", "zimmer": [400], "status": "storniert", "gesamtpreis": 685.08},
]

def tests_ausfuehren():
    print("=== Hotelstatistiken ===")
    print("Test ganzer Oktober:")
    buchungsanzahl_und_wert(TEST_BUCHUNGEN, "01.10.2026", "31.10.2026")
    print("Test 01.10. bis 11.10.:")
    buchungsanzahl_und_wert(TEST_BUCHUNGEN, "01.10.2026", "11.10.2026")
    print("Test ganzer November:")
    buchungsanzahl_und_wert(TEST_BUCHUNGEN, "01.11.2026", "30.11.2026")
    print("Test pruefe_zeitraum:")
    buchungsanzahl_und_wert(TEST_BUCHUNGEN, "31.10.2026", "01.10.2026")
    buchungsanzahl_und_wert(TEST_BUCHUNGEN, "31.02.2026", "10.03.2026")
    print("Test zimmerart_von:")
    print(zimmerart_von(100))
    print(zimmerart_von(400))
    print(zimmerart_von(999))
    print("Test meistgebuchte_zimmerart:")
    meistgebuchte_zimmerart(TEST_BUCHUNGEN, "01.10.2026", "31.10.2026")
    meistgebuchte_zimmerart(TEST_BUCHUNGEN, "01.10.2026", "11.10.2026")
    meistgebuchte_zimmerart(TEST_BUCHUNGEN, "01.11.2026", "30.11.2026")
    print("Test status_von_zimmer:")
    print(status_von_zimmer(TEST_BUCHUNGEN, 200, text_zu_datum("12.10.2026")))
    print(status_von_zimmer(TEST_BUCHUNGEN, 301, text_zu_datum("12.10.2026")))
    print(status_von_zimmer(TEST_BUCHUNGEN, 400, text_zu_datum("12.10.2026")))
    print(status_von_zimmer(TEST_BUCHUNGEN, 200, text_zu_datum("14.10.2026")))
    print("Test zimmer_status_fuer_datum:")
    zimmer_status_fuer_datum(TEST_BUCHUNGEN, "12.10.2026")
    zimmer_status_fuer_datum(TEST_BUCHUNGEN, "31.02.2026")


tests_ausfuehren()