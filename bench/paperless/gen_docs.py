#!/usr/bin/env python3
"""Generate ~20 made-up German documents (all names, addresses, IBANs fictitious) as ground-truth text + rendered PNG
(A4, 150 dpi), plus degraded copies: scan (fade, skew, blur) and photo (perspective, uneven light, low-res, JPEG).
Deterministic (seed 7). Output: docs/<id>.txt, img/<id>_clean.png, img/<id>_scan.jpg, img/<id>_photo.jpg, docs/index.json"""
import json, os, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import matplotlib
R = random.Random(7)
F = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data/fonts/ttf")
SANS, BOLD, MONO, SERIF = (os.path.join(F, f) for f in ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf", "DejaVuSansMono.ttf", "DejaVuSerif.ttf"))
OUT = os.path.dirname(os.path.abspath(__file__)); os.makedirs(f"{OUT}/docs", exist_ok=True); os.makedirs(f"{OUT}/img", exist_ok=True)

def eur(x): return f"{x:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")
def iban(): return "DE00 " + " ".join(f"{R.randint(0, 9999):04d}" for _ in range(4)) + f" {R.randint(0, 99):02d}"
first = ["Alex", "Sam", "Jona", "Mira", "Lea", "Tom", "Nina", "Paul", "Ella", "Ben"]; last = ["Berger", "Hartmann", "Krüger", "Lindner", "Schäfer", "Wagner", "Brandt", "Engel"]
streets = ["Ahornweg 7", "Birkenstraße 12", "Am Mühlbach 3", "Lindenallee 21", "Rosenstraße 5a", "Uferweg 18"]
cities = ["34119 Kassel", "34125 Kassel", "34131 Kassel", "34233 Fuldatal", "34253 Lohfelden"]
def person(): return f"{R.choice(first)} {R.choice(last)}", R.choice(streets), R.choice(cities)
def date(m=None, y=2026): return f"{R.randint(1, 28):02d}.{m or R.randint(1, 12):02d}.{y}"

DOCS = []
def add(kind, lines, title): DOCS.append({"id": f"syn{len(DOCS)+1:02d}", "kind": kind, "title": title, "lines": lines})

# invoices with tables
for shop, items in [("Elektro Vogt Meisterbetrieb", [("Fehlersuche Stromkreis", 1, 68.0), ("FI/LS-Schalter 40 A", 1, 89.5), ("Anfahrtspauschale", 1, 35.0)]),
                    ("Sanitär Ludwig GmbH", [("Wartung Gastherme", 1, 129.0), ("Dichtungssatz", 2, 7.9), ("Arbeitszeit je 1/4 Std.", 3, 18.5)]),
                    ("Gartenbau Grünzeit", [("Heckenschnitt 25 m", 1, 210.0), ("Grünschnittentsorgung", 1, 45.0)]),
                    ("Malerbetrieb Farbwerk", [("Wand streichen Wohnzimmer m²", 42, 8.9), ("Abdeckmaterial", 1, 24.0), ("Spachtelarbeiten Std.", 2, 52.0)]),
                    ("Computerhilfe Nordstadt", [("Einrichtung WLAN-Router", 1, 79.0), ("Datenrettung USB-Stick", 1, 49.0)])]:
    n, s, c = person(); nr = f"{2026}-{R.randint(1000, 9999)}"; d = date(11)
    lines = [shop, f"{R.choice(streets)} · {R.choice(cities)} · Tel. 0561 {R.randint(100000, 999999)}", "", f"{n}", s, c, "",
             f"Rechnung Nr. {nr}", f"Rechnungsdatum: {d}", "", "Pos.  Bezeichnung                         Menge   Einzelpreis   Gesamt"]
    net = 0
    for i, (t, q, p) in enumerate(items, 1):
        net += q * p; lines.append(f"{i:<5} {t:<35} {q:>5}   {eur(p):>11}   {eur(q*p):>10}")
    vat = round(net * 0.19, 2)
    lines += ["", f"Nettobetrag: {eur(net)}", f"zzgl. 19 % USt.: {eur(vat)}", f"Rechnungsbetrag: {eur(net+vat)}", "",
              "Zahlbar innerhalb von 14 Tagen ohne Abzug auf folgendes Konto:", f"IBAN {iban()} · BIC TESTDEFFXXX", "Vielen Dank für Ihren Auftrag!"]
    add("invoice", lines, f"Rechnung {shop}")
# receipts
for shop, items in [("FRISCHEMARKT KASSEL-WEST", [("Vollmilch 1,5% 1L", 1.19), ("Haferflocken 500g", 0.89), ("Äpfel Elstar kg", 2.49), ("Brot Dinkel", 2.95), ("Pfand", -0.25)]),
                    ("BAUMARKT HAMMERHART", [("Schrauben 4x40 100St", 4.99), ("Dübel 6mm 50St", 3.49), ("Abdeckfolie 4x5m", 6.99)]),
                    ("APOTHEKE AM MARKT", [("Nasenspray 10ml", 4.95), ("Pflaster sortiert", 3.20)])]:
    tot = sum(p for _, p in items); lines = [shop, f"{R.choice(streets)}, {R.choice(cities)}", "", f"{date(12)}  {R.randint(8, 19):02d}:{R.randint(0, 59):02d}  Kasse {R.randint(1, 6)}", ""]
    lines += [f"{t:<26}{eur(p):>12}" for t, p in items] + ["-" * 38, f"{'SUMME':<26}{eur(tot):>12}", f"{'Karte':<26}{eur(tot):>12}", "", f"MwSt 7%/19% enthalten", f"Beleg-Nr. {R.randint(10000, 99999)}", "Vielen Dank für Ihren Einkauf"]
    add("receipt", lines, f"Kassenbon {shop.title()}")
# letters
n, s, c = person()
add("letter", ["Stadtwerke Kassel-Land (fiktiv)", "Kundenservice · Postfach 10 20 30 · 34001 Kassel", "", n, s, c, "", f"Kassel, {date(11)}",
     f"Kundennummer: {R.randint(1000000, 9999999)}", "", "Anpassung Ihres Abschlags für Strom", "", f"Sehr geehrte Kundin, sehr geehrter Kunde,",
     "aufgrund Ihres Verbrauchs von 3.412 kWh im letzten Abrechnungszeitraum", "passen wir Ihren monatlichen Abschlag ab dem 01.01.2027", "von 92,00 € auf 98,00 € an. Der Abschlag wird wie gewohnt",
     "zum 15. eines Monats von Ihrem Konto eingezogen.", "", "Mit freundlichen Grüßen", "Ihre Stadtwerke Kassel-Land"], "Abschlagsanpassung Strom")
n, s, c = person()
add("letter", ["Musterversicherung AG (fiktiv)", "Hauptverwaltung · 50000 Köln", "", n, s, c, "", f"Köln, {date(10)}", "Versicherungsschein-Nr. HR-4471-2290", "",
     "Ihre Hausratversicherung: Beitragsanpassung 2027", "", f"Guten Tag {n},", "zum 01.01.2027 erhöht sich der Jahresbeitrag Ihrer Hausratversicherung",
     "von 148,20 € auf 156,90 €. Die Versicherungssumme beträgt weiterhin 65.000 €.", "Sie haben ein Sonderkündigungsrecht bis einen Monat nach Zugang dieses Schreibens.", "",
     "Freundliche Grüße", "Musterversicherung AG"], "Beitragsanpassung Hausrat")
n, s, c = person()
add("letter", ["Praxis Dr. med. K. Sommer (fiktiv)", "Zahnarztpraxis · Kirchweg 2 · 34117 Kassel", "", n, s, c, "", f"Kassel, {date(12)}", "",
     "Terminerinnerung", "", "Sehr geehrte Patientin, sehr geehrter Patient,", "wir erinnern Sie an Ihren Termin zur Kontrolle und professionellen Zahnreinigung",
     "am Dienstag, 12. Januar 2027, um 08:30 Uhr.", "Bitte bringen Sie Ihre Versichertenkarte mit. Falls Sie den Termin nicht wahrnehmen",
     "können, sagen Sie bitte mindestens 24 Stunden vorher ab.", "", "Ihr Praxisteam"], "Terminerinnerung Zahnarzt")
n, s, c = person()
add("letter", ["Finanzamt Kassel II (fiktiv)", "Goethestraße 43 · 34119 Kassel", "", n, s, c, "", f"Steuernummer 026/123/{R.randint(10000, 99999)}", f"Datum {date(9)}", "",
     "Bescheid für 2025 über Einkommensteuer", "", "Festgesetzt werden:", "Einkommensteuer                 4.812,00 €", "Solidaritätszuschlag                0,00 €",
     "Kirchensteuer ev                   0,00 €", "", "Abrechnung:", "bereits gezahlt (Lohnsteuer)     5.390,00 €", "Erstattung                         578,00 €", "",
     "Der Erstattungsbetrag wird auf das angegebene Konto überwiesen."], "Einkommensteuerbescheid 2025")
n, s, c = person()
add("letter", ["Kita Sonnenblume (fiktiv)", "Am Spielplatz 4 · 34125 Kassel", "", "Liebe Eltern,", "", "unsere Kita bleibt an folgenden Tagen geschlossen:",
     "- 24.12.2026 bis 01.01.2027 (Weihnachtsferien)", "- 05.02.2027 (Teamfortbildung)", "- 14.05.2027 (Brückentag)", "",
     "Der Elternbeitrag für 2027 beträgt unverändert 185,00 € im Monat zzgl. 62,00 € Essensgeld.", "Bitte denken Sie an wetterfeste Kleidung und Wechselsachen.", "",
     "Herzliche Grüße", "Ihr Kita-Team"], "Schließtage Kita 2027")
# forms
n, s, c = person()
add("form", ["SEPA-Lastschriftmandat", "", "Zahlungsempfänger: Sportverein TSV Kassel-Ost 1898 e. V. (fiktiv)", "Gläubiger-Identifikationsnummer: DE00ZZZ00000123456", f"Mandatsreferenz: M-{R.randint(10000, 99999)}", "",
     f"Kontoinhaber: {n}", f"Anschrift: {s}, {c}", f"IBAN: {iban()}", "BIC: TESTDEFFXXX", "Kreditinstitut: Testbank Kassel", "",
     "Ich ermächtige den Zahlungsempfänger, Zahlungen von meinem Konto mittels Lastschrift einzuziehen.", "Mitgliedsbeitrag: 12,50 € monatlich", "",
     f"Ort, Datum: Kassel, {date(12)}", "Unterschrift: ______________________"], "SEPA-Mandat Sportverein")
n, s, c = person()
add("form", ["Anmeldung zur Wintersportwoche 2027", "Gesamtschule Am Park (fiktiv)", "", f"Name des Kindes: {R.choice(first)} {n.split()[1]}", "Klasse: 6b", "Geburtsdatum: 03.04.2015",
     "Allergien/Unverträglichkeiten: keine", "Schwimmer: [x] ja  [ ] nein", "Skikenntnisse: [ ] keine  [x] Anfänger  [ ] Fortgeschritten", "",
     "Eigenanteil: 185,00 €, zu überweisen bis 15.01.2027", f"Erziehungsberechtigte/r: {n}", f"Telefon im Notfall: 0170 {R.randint(1000000, 9999999)}", "",
     "Datum, Unterschrift: ______________________"], "Anmeldung Wintersportwoche")
# bank / payslip / contract snippets
n, s, c = person()
lines = ["Testbank Kassel eG (fiktiv)", "Kontoauszug Nr. 11/2026", f"Kontoinhaber: {n}", f"IBAN: {iban()}", "", "Datum       Buchungstext                          Betrag"]
bal = 1523.40; lines.append(f"01.11.2026  Alter Kontostand                   {eur(bal):>12}")
for d, t, a in [("01.11.2026", "Miete November Hausverwaltung", -890.0), ("03.11.2026", "Gehalt Muster GmbH", 2754.12), ("05.11.2026", "Stadtwerke Abschlag Strom", -92.0),
                ("12.11.2026", "Kartenzahlung Frischemarkt", -63.48), ("20.11.2026", "Rundfunkbeitrag", -55.08), ("28.11.2026", "Musterversicherung Hausrat", -148.2)]:
    bal += a; lines.append(f"{d}  {t:<34}{eur(a):>12}")
lines += [f"30.11.2026  Neuer Kontostand                   {eur(bal):>12}"]
add("statement", lines, "Kontoauszug 11/2026")
n, s, c = person()
add("payslip", ["Muster GmbH (fiktiv) · Personalabteilung", f"Entgeltabrechnung November 2026 für {n}", "Personalnummer 004711 · Steuerklasse 1 · Kinderfreibetrag 0", "",
     "Bruttobezüge", "Gehalt                          3.950,00 €", "Fahrtkostenzuschuss                 40,00 €", "Gesamtbrutto                    3.990,00 €", "",
     "Abzüge", "Lohnsteuer                        482,25 €", "Krankenversicherung               338,15 €", "Rentenversicherung                371,07 €",
     "Arbeitslosenversicherung           51,87 €", "Pflegeversicherung                 72,82 €", "", "Auszahlungsbetrag               2.673,84 €"], "Entgeltabrechnung 11/2026")
n, s, c = person()
add("contract", ["Mobilfunkvertrag – Auftragsbestätigung", "Funkfix Telekommunikation GmbH (fiktiv)", "", f"Kunde: {n}, {s}, {c}", f"Vertragsnummer: FF-{R.randint(100000, 999999)}",
     "Tarif: Funkfix Smart 20 GB", "Monatlicher Grundpreis: 14,99 €", "Einmaliger Anschlusspreis: 39,99 €", "Mindestvertragslaufzeit: 24 Monate",
     "Kündigungsfrist danach: 1 Monat", "Vertragsbeginn: 01.12.2026", "", "Ihre Rufnummer: 0151 2345 6789 (Mitnahme)"], "Mobilfunkvertrag")
n, s, c = person()
add("letter", ["Kfz-Werkstatt Radwechsel (fiktiv)", "Industriestraße 9 · 34253 Lohfelden", "", n, s, c, "", "Kostenvoranschlag Nr. KV-2026-318", f"Fahrzeug: VW Golf, Kennzeichen KS-AB 123, Datum {date(12)}", "",
     "Pos.  Leistung                          Betrag", "1     Bremsbeläge vorn erneuern         189,00 €", "2     Bremsscheiben vorn                 214,00 €", "3     Bremsflüssigkeit wechseln           69,00 €",
     "Summe brutto                            472,00 €", "", "Der Kostenvoranschlag ist 4 Wochen gültig."], "Kostenvoranschlag Kfz")
for d in DOCS: d["text"] = "\n".join(d["lines"])

def render(doc):
    W, H = 1240, 1754; img = Image.new("L", (W, H), 255); dr = ImageDraw.Draw(img)
    mono = doc["kind"] in ("invoice", "receipt", "statement", "payslip") or any("  " in l for l in doc["lines"])
    f = ImageFont.truetype(MONO if mono else (SERIF if doc["kind"] == "letter" else SANS), 22 if mono else 24)
    fb = ImageFont.truetype(BOLD, 28); y = 110
    for i, l in enumerate(doc["lines"]):
        dr.text((110, y), l, font=fb if i == 0 else f, fill=0); y += 40 if i == 0 else 34
    return img
def scan(img, r):
    im = ImageEnhance.Contrast(img).enhance(0.55); im = ImageEnhance.Brightness(im).enhance(1.15)
    im = im.rotate(r.uniform(2, 5) * r.choice([-1, 1]), resample=Image.BICUBIC, expand=False, fillcolor=235)
    return im.filter(ImageFilter.GaussianBlur(1.1))
def photo(img, r):
    W, H = img.size; dx = int(W * 0.06); dy = int(H * 0.04)
    coeffs = [1 + r.uniform(-0.04, 0.04), r.uniform(-0.05, 0.05), -dx * r.random(), r.uniform(-0.03, 0.03), 1 + r.uniform(-0.04, 0.04), -dy * r.random(), r.uniform(-4e-5, 4e-5), r.uniform(-4e-5, 4e-5)]
    im = img.transform((W, H), Image.PERSPECTIVE, coeffs, Image.BICUBIC, fillcolor=120)
    grad = Image.linear_gradient("L").resize((W, H)).rotate(r.choice([0, 90, 180, 270]), expand=False)
    im = Image.blend(im, Image.eval(grad, lambda v: 255 - v // 3), 0.25)
    return im.resize((W * 55 // 100, H * 55 // 100), Image.BILINEAR).filter(ImageFilter.GaussianBlur(0.6))
idx = []
for d in DOCS:
    r = random.Random(d["id"]); open(f"{OUT}/docs/{d['id']}.txt", "w").write(d["text"] + "\n")
    im = render(d); im.save(f"{OUT}/img/{d['id']}_clean.png")
    scan(im, r).convert("RGB").save(f"{OUT}/img/{d['id']}_scan.jpg", quality=70)
    photo(im, r).convert("RGB").save(f"{OUT}/img/{d['id']}_photo.jpg", quality=35)
    idx.append({"id": d["id"], "kind": d["kind"], "title": d["title"], "lines": len(d["lines"]), "chars": len(d["text"])})
json.dump(idx, open(f"{OUT}/docs/index.json", "w"), ensure_ascii=False, indent=1)
print(len(idx), "documents,", 3 * len(idx), "images")
