from zusatzleistungen import *


def tests_ausfuehren():
    print("Test 1: Halbpension, 2 Gäste, 2 Nächte")
    zusatzkosten_anzeigen(zusatzkosten_berechnen("halbpension", False, 2, 2))

    print("\nTest 2: Nur Parkplatz, 2 Gäste, 3 Nächte")
    zusatzkosten_anzeigen(zusatzkosten_berechnen("keine", True, 2, 3))

    print("\nTest 3: Vollpension, Parkplatz, 1 Gast, 3 Nächte")
    zusatzkosten_anzeigen(zusatzkosten_berechnen("vollpension", True, 1, 3))

    print("\nTest 4: Keine Zusatzleistungen")
    zusatzkosten_anzeigen(zusatzkosten_berechnen("keine", False, 2, 3))

tests_ausfuehren()