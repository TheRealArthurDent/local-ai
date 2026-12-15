#!/usr/bin/env python3
"""Paperless-style classification set: a household taxonomy and 40 made-up German document texts with known labels
(correspondent, document type, tags, expected title). Deterministic (seed 11). Writes classify/taxonomy.json, classify/docs.json."""
import json, os, random
R = random.Random(11); H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(f"{H}/classify", exist_ok=True)
CORR = ["Stadtwerke Kassel-Land", "Musterversicherung AG", "Finanzamt Kassel II", "Testbank Kassel eG", "Muster GmbH",
        "Hausverwaltung Kranich & Söhne", "Kita Sonnenblume", "Gesamtschule Am Park", "Praxis Dr. Sommer", "Funkfix Telekommunikation",
        "Elektro Vogt", "Kfz-Werkstatt Radwechsel", "Krankenkasse Gesundplus", "Paketblitz Versand", "Wasserverband Fulda-Nord"]
TYPES = ["Rechnung", "Vertrag", "Bescheid", "Kontoauszug", "Lohnabrechnung", "Schreiben", "Mahnung", "Versicherungsschein"]
TAGS = ["Strom", "Wasser", "Heizung", "Miete", "Steuer", "Versicherung", "Auto", "Gesundheit", "Kinder", "Schule", "Bank", "Gehalt",
        "Handwerker", "Telefon & Internet", "Online-Kauf", "Garantie", "Kündigung", "Frist", "Erstattung", "Preiserhöhung"]
def eur(x): return f"{x:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")
def d(m=None): return f"{R.randint(1, 28):02d}.{m or R.randint(1, 12):02d}.2026"
S = []  # (corr, type, tags, title, text)
def add(c, t, tags, title, text): S.append({"correspondent": c, "document_type": t, "tags": sorted(tags), "title": title, "text": text})
for i in range(2):
    a = R.choice([3120, 3412, 2890]); add(CORR[0], "Rechnung", ["Strom"], "Jahresabrechnung Strom",
        f"Stadtwerke Kassel-Land\nJahresabrechnung Strom 2026\nVerbrauch {a} kWh, Arbeitspreis 0,3120 €/kWh, Grundpreis 12,90 € im Monat.\nGesamtbetrag {eur(a*0.312+154.8)}, abzüglich Abschläge {eur(1104)}. Nachzahlung fällig bis {d(1)}.")
    add(CORR[0], "Schreiben", ["Strom", "Preiserhöhung"], "Preisanpassung Strom",
        f"Stadtwerke Kassel-Land\nIhr Stromtarif: Preisanpassung zum 01.0{i+2}.2027\nDer Arbeitspreis steigt von 0,3120 € auf 0,3390 € je kWh. Sie haben ein Sonderkündigungsrecht bis zum Inkrafttreten.")
    add(CORR[1], "Versicherungsschein", ["Versicherung"], "Versicherungsschein Hausrat" if i == 0 else "Versicherungsschein Haftpflicht",
        f"Musterversicherung AG\nVersicherungsschein Nr. {'HR' if i == 0 else 'PH'}-{R.randint(1000, 9999)}\n{'Hausratversicherung, Versicherungssumme 65.000 €' if i == 0 else 'Privathaftpflicht, Deckungssumme 10 Mio. €'}, Jahresbeitrag {eur(R.choice([148.2, 89.9]))}, Beginn 01.01.2027.")
    add(CORR[1], "Schreiben", ["Versicherung", "Preiserhöhung"], "Beitragsanpassung Versicherung",
        f"Musterversicherung AG\nBeitragsanpassung zum 01.01.2027\nIhr Jahresbeitrag erhöht sich von {eur(148.2)} auf {eur(156.9)}. Sonderkündigungsrecht innerhalb eines Monats.")
    add(CORR[2], "Bescheid", ["Steuer", "Erstattung"], "Einkommensteuerbescheid 2025",
        f"Finanzamt Kassel II\nBescheid für 2025 über Einkommensteuer\nFestgesetzt: {eur(4812 + i*300)}. Bereits gezahlt: {eur(5390 + i*120)}. Erstattung: {eur(578 - i*180)}.")
    add(CORR[3], "Kontoauszug", ["Bank"], f"Kontoauszug {10+i}/2026",
        f"Testbank Kassel eG\nKontoauszug Nr. {10+i}/2026\nAlter Kontostand {eur(1523.4)}\n01.{10+i}. Miete -890,00\n03.{10+i}. Gehalt Muster GmbH +2.754,12\nNeuer Kontostand {eur(3387.52)}")
    add(CORR[4], "Lohnabrechnung", ["Gehalt"], f"Entgeltabrechnung {['Oktober', 'November'][i]} 2026",
        f"Muster GmbH · Personalabteilung\nEntgeltabrechnung {['Oktober', 'November'][i]} 2026\nGesamtbrutto 3.990,00 €, Lohnsteuer 482,25 €, Sozialversicherung 833,91 €, Auszahlung 2.673,84 €.")
    add(CORR[5], "Rechnung", ["Miete", "Heizung", "Wasser"], "Betriebskostenabrechnung 2025",
        f"Hausverwaltung Kranich & Söhne GmbH\nBetriebskostenabrechnung 2025\nHeizung und Warmwasser {eur(1512.3)}, Wasser {eur(418.9)}, Müll 236,00 €. Nachzahlung {eur(206.4 + i*20)} bis 15.01.2027.")
    add(CORR[5], "Schreiben", ["Miete", "Preiserhöhung"], "Mieterhöhung",
        f"Hausverwaltung Kranich & Söhne GmbH\nMieterhöhung nach § 558 BGB\nDie Nettokaltmiete steigt ab 01.03.2027 von 780,00 € auf 820,00 €. Bitte stimmen Sie bis {d(1)} schriftlich zu.")
    add(CORR[6], "Schreiben", ["Kinder"], "Schließtage Kita 2027",
        f"Kita Sonnenblume\nLiebe Eltern,\ndie Kita schließt vom 24.12.2026 bis 01.01.2027 sowie am 05.02.2027. Elternbeitrag 2027 unverändert {eur(185)}.")
    add(CORR[7], "Schreiben", ["Kinder", "Schule", "Frist"], "Elternbrief Wintersportwoche",
        f"Gesamtschule Am Park\nElternbrief Klasse 6b\nAnmeldung zur Wintersportwoche bis 16.12.2026, Eigenanteil 185,00 €. Weihnachtskonzert am 17.12. um 18 Uhr.")
    add(CORR[8], "Rechnung", ["Gesundheit"], "Privatrechnung Zahnarzt",
        f"Praxis Dr. med. K. Sommer\nPrivatliquidation nach GOZ\nProfessionelle Zahnreinigung, Behandlungsdatum {d(11)}. Rechnungsbetrag {eur(R.choice([98.4, 112.6]))}, zahlbar in 30 Tagen.")
    add(CORR[9], "Vertrag", ["Telefon & Internet"], "Mobilfunkvertrag",
        f"Funkfix Telekommunikation GmbH\nAuftragsbestätigung Mobilfunkvertrag\nTarif Smart 20 GB, 14,99 € monatlich, Mindestlaufzeit 24 Monate, Vertragsbeginn 01.12.2026.")
    add(CORR[9], "Mahnung", ["Telefon & Internet", "Frist"], "Zahlungserinnerung Mobilfunk",
        f"Funkfix Telekommunikation GmbH\nZahlungserinnerung\nDie Rechnung vom {d(10)} über 14,99 € ist noch offen. Bitte zahlen Sie bis {d(12)}, sonst berechnen wir 5,00 € Mahngebühr.")
    add(CORR[10], "Rechnung", ["Handwerker"], "Rechnung Elektroarbeiten",
        f"Elektro Vogt Meisterbetrieb\nRechnung Nr. 2026-{R.randint(1000, 9999)}\nAustausch FI-Schutzschalter, Montage Steckdose, Anfahrt. Rechnungsbetrag {eur(362.36)}. Lohnanteil 205,87 € (§ 35a EStG).")
    add(CORR[11], "Rechnung", ["Auto", "Handwerker"], "Rechnung Bremsen" if i == 0 else "Rechnung Inspektion",
        f"Kfz-Werkstatt Radwechsel\nRechnung\nFahrzeug VW Golf KS-AB 123. {'Bremsbeläge und Bremsscheiben vorn erneuert' if i == 0 else 'Inspektion nach Herstellervorgabe, Ölwechsel'}. Summe {eur(R.choice([472.0, 289.9]))}.")
    add(CORR[12], "Bescheid", ["Gesundheit", "Versicherung"], "Beitragsbescheid Krankenkasse",
        f"Krankenkasse Gesundplus\nBeitragsbescheid 2027\nDer Zusatzbeitrag steigt auf 2,9 %. Ihr monatlicher Beitrag beträgt ab 01.01.2027 {eur(R.choice([338.15, 352.4]))}. Sonderkündigungsrecht.")
    add(CORR[13], "Rechnung", ["Online-Kauf", "Garantie"], "Rechnung Online-Bestellung",
        f"Paketblitz Versand GmbH\nRechnung zur Bestellung {R.randint(100000, 999999)}\n1 × Akku-Bohrschrauber 18 V, 89,99 €, Versand 0,00 €. 2 Jahre Herstellergarantie. Rückgabe 30 Tage.")
    add(CORR[14], "Bescheid", ["Wasser"], "Gebührenbescheid Wasser/Abwasser",
        f"Wasserverband Fulda-Nord\nGebührenbescheid 2026\nFrischwasser 112 m³ × 2,41 €, Abwasser 112 m³ × 3,05 €. Gesamt {eur(112*5.46)}. Fällig in vier Raten.")
R.shuffle(S)
for i, s in enumerate(S, 1): s["id"] = f"cls{i:02d}"
json.dump({"correspondents": CORR, "document_types": TYPES, "tags": TAGS}, open(f"{H}/classify/taxonomy.json", "w"), ensure_ascii=False, indent=1)
json.dump(S, open(f"{H}/classify/docs.json", "w"), ensure_ascii=False, indent=1)
print(len(S), "documents")
