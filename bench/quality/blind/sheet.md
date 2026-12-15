# Blind judging sheet

Score each answer 1–5 (5 = correct, complete, natural German, fits the task; 1 = wrong or unusable).
Note factual errors. Don't try to guess the model.

## doc01 (document)

**Prompt:**

> Fasse diesen Brief in drei Sätzen zusammen.
>
> ---
> Hausverwaltung Kranich & Söhne GmbH · Lindenallee 14 · 34117 Kassel
> An: Familie Berger, Ahornweg 7, Whg. 3, 34119 Kassel
> Kassel, 2. Dezember 2026
>
> Betriebskostenabrechnung 2025 für die Wohnung Ahornweg 7, Whg. 3
>
> Sehr geehrte Familie Berger,
> anbei erhalten Sie die Betriebskostenabrechnung für den Zeitraum 01.01.2025 bis 31.12.2025. Die umlagefähigen Kosten
> Ihrer Wohnung betragen insgesamt 2.846,40 €. Darin enthalten sind Heizung und Warmwasser 1.512,30 €, Wasser und Abwasser
> 418,90 €, Müllabfuhr 236,00 €, Gebäudeversicherung 312,80 €, Hausmeisterdienst 244,00 € sowie Treppenhausreinigung 122,40 €.
> Ihre Vorauszahlungen beliefen sich auf 12 × 220,00 € = 2.640,00 €. Daraus ergibt sich eine Nachzahlung von 206,40 €,
> die wir bis zum 15. Januar 2027 auf das bekannte Konto (IBAN DE00 1234 5678 9012 3456 78) zu überweisen bitten.
> Aufgrund der gestiegenen Energiepreise passen wir Ihre monatliche Vorauszahlung ab Februar 2027 auf 245,00 € an.
> Einwände gegen die Abrechnung können Sie innerhalb von zwölf Monaten nach Zugang schriftlich erheben. Belege können
> nach Terminvereinbarung in unserem Büro eingesehen werden.
> Mit freundlichen Grüßen
> i. A. Petra Kranich
> ---

**Reference (for the judge):** Betriebskostenabrechnung 2025: Kosten 2.846,40 €, Vorauszahlung 2.640 €, Nachzahlung 206,40 € bis 15.01.2027; Vorauszahlung ab Feb 2027 245 €; Einwände 12 Monate.

### Answer `aba525`

Die Betriebskostenabrechnung für 2025 beläuft sich auf 2.846,40 €, wovon eine Nachzahlung von 206,40 € fällig ist. Die Zahlung ist bis zum 15. Januar 2027 auf das angegebene Konto zu leisten. Ab Februar 2027 wird die monatliche Vorauszahlung auf 245,00 € angehoben.

Score: __ / 5   Notes:

### Answer `1d5a5e`

Die Hausverwaltung sendet die Betriebskostenabrechnung für 2025 mit einem Gesamtbetrag von 2.846,40 € an die Familie Berger. Da die Vorauszahlungen 2.640,00 € betrugen, ist eine Nachzahlung von 206,40 € bis zum 15. Januar 2027 fällig. Ab Februar 2027 wird die monatliche Vorauszahlung aufgrund gestiegener Energiepreise auf 245,00 € erhöht.

Score: __ / 5   Notes:

### Answer `a3e11f`

Die Hausverwaltung Kranich & Söhne GmbH sendet der Familie Berger die Betriebskostenabrechnung für das Jahr 2025, die insgesamt 2.846,40 € umlagefähige Kosten ausweist. Da die Vorauszahlungen von 2.640,00 € niedriger sind, wird eine Nachzahlung von 206,40 € bis zum 15. Januar 2027 gefordert. Ab Februar 2027 wird die monatliche Vorauszahlung aufgrund gestiegener Energiepreise auf 245,00 € erhöht.

Score: __ / 5   Notes:

### Answer `e7e16f`

Die Hausverwaltung informiert die Familie Berger über die Betriebskostenabrechnung für das Jahr 2025. Aufgrund der Gesamtkosten von 2.846,40 € und geleisteten Vorauszahlungen ist eine Nachzahlung von 206,40 € bis zum 15. Januar 2027 fällig. Ab Februar 2027 wird die monatliche Vorauszahlung aufgrund gestiegener Energiepreise auf 245,00 € erhöht.

Score: __ / 5   Notes:

### Answer `e3a565`

Die Betriebskostenabrechnung für 2025 beträgt 2.846,40 €, wovon eine Nachzahlung von 206,40 € fällig ist. Die Vorauszahlungen wurden bereits auf das angegebene Konto überwiesen. Ab Februar 2027 wird die monatliche Vorauszahlung auf 245,00 € angepasst.

Score: __ / 5   Notes:

### Answer `cc01bd`

Die Hausverwaltung Kranich & Söhne GmbH teilt der Familie Berger mit, dass die umlagefähigen Betriebskosten für das Jahr 2025 insgesamt 2.846,40 € betragen, wovon Heizung und Warmwasser mit 1.512,30 € den größten Posten ausmachen. Da die geleisteten Vorauszahlungen nur 2.640,00 € beliefen, steht eine Nachzahlung von 206,40 € offen, die bis zum 15. Januar 2027 fällig ist. Ab Februar 2027 wird die monatliche Vorauszahlung aufgrund gestiegener Energiepreise von 220,00 € auf 245,00 € angehoben.

Score: __ / 5   Notes:

## doc02 (document)

**Prompt:**

> Wie viel muss ich nachzahlen und bis wann? Wie hoch ist die neue monatliche Vorauszahlung?
>
> ---
> Hausverwaltung Kranich & Söhne GmbH · Lindenallee 14 · 34117 Kassel
> An: Familie Berger, Ahornweg 7, Whg. 3, 34119 Kassel
> Kassel, 2. Dezember 2026
>
> Betriebskostenabrechnung 2025 für die Wohnung Ahornweg 7, Whg. 3
>
> Sehr geehrte Familie Berger,
> anbei erhalten Sie die Betriebskostenabrechnung für den Zeitraum 01.01.2025 bis 31.12.2025. Die umlagefähigen Kosten
> Ihrer Wohnung betragen insgesamt 2.846,40 €. Darin enthalten sind Heizung und Warmwasser 1.512,30 €, Wasser und Abwasser
> 418,90 €, Müllabfuhr 236,00 €, Gebäudeversicherung 312,80 €, Hausmeisterdienst 244,00 € sowie Treppenhausreinigung 122,40 €.
> Ihre Vorauszahlungen beliefen sich auf 12 × 220,00 € = 2.640,00 €. Daraus ergibt sich eine Nachzahlung von 206,40 €,
> die wir bis zum 15. Januar 2027 auf das bekannte Konto (IBAN DE00 1234 5678 9012 3456 78) zu überweisen bitten.
> Aufgrund der gestiegenen Energiepreise passen wir Ihre monatliche Vorauszahlung ab Februar 2027 auf 245,00 € an.
> Einwände gegen die Abrechnung können Sie innerhalb von zwölf Monaten nach Zugang schriftlich erheben. Belege können
> nach Terminvereinbarung in unserem Büro eingesehen werden.
> Mit freundlichen Grüßen
> i. A. Petra Kranich
> ---

**Reference (for the judge):** 206,40 € bis 15. Januar 2027; neue Vorauszahlung 245,00 € ab Februar 2027.

### Answer `bcb2a3`

Hier sind die gewünschten Informationen aus dem Schreiben:

*   **Nachzahlung:** 206,40 €
*   **Frist:** Bis zum 15. Januar 2027
*   **Neue monatliche Vorauszahlung:** 245,00 € (ab Februar 2027)

Score: __ / 5   Notes:

### Answer `6e1fcb`

**Nachzahlung:** 206,40 €, fällig bis zum **15. Januar 2027**.

**Neue monatliche Vorauszahlung:** Ab Februar 2027 **245,00 €** (zuvor 220,00 €).

Score: __ / 5   Notes:

### Answer `3c4a40`

Sie müssen **206,40 €** nachzahlen.

*   **Frist:** Bis zum **15. Januar 2027**.
*   **Neue monatliche Vorauszahlung:** Ab Februar 2027 beträgt sie **245,00 €**.

Score: __ / 5   Notes:

### Answer `12245e`

Sie müssen **206,40 € nachzahlen** bis zum **15. Januar 2027**.

Die neue monatliche Vorauszahlung beträgt ab **Februar 2027** **245,00 €**.

Score: __ / 5   Notes:

### Answer `7395c0`

**Nachzahlung:** 206,40 €, bis zum **15. Januar 2027**.

**Neue Vorauszahlung:** **245,00 €** pro Monat, ab Februar 2027.

Score: __ / 5   Notes:

### Answer `04ca78`

Sie müssen **206,40 € nachzahlen**, bis zum **15. Januar 2027**.

Die neue monatliche Vorauszahlung ab **Februar 2027** beträgt **245,00 €**.

Score: __ / 5   Notes:

## doc03 (document)

**Prompt:**

> Welcher Kostenposten ist der größte, und wie viel Prozent der Gesamtkosten macht er aus?
>
> ---
> Hausverwaltung Kranich & Söhne GmbH · Lindenallee 14 · 34117 Kassel
> An: Familie Berger, Ahornweg 7, Whg. 3, 34119 Kassel
> Kassel, 2. Dezember 2026
>
> Betriebskostenabrechnung 2025 für die Wohnung Ahornweg 7, Whg. 3
>
> Sehr geehrte Familie Berger,
> anbei erhalten Sie die Betriebskostenabrechnung für den Zeitraum 01.01.2025 bis 31.12.2025. Die umlagefähigen Kosten
> Ihrer Wohnung betragen insgesamt 2.846,40 €. Darin enthalten sind Heizung und Warmwasser 1.512,30 €, Wasser und Abwasser
> 418,90 €, Müllabfuhr 236,00 €, Gebäudeversicherung 312,80 €, Hausmeisterdienst 244,00 € sowie Treppenhausreinigung 122,40 €.
> Ihre Vorauszahlungen beliefen sich auf 12 × 220,00 € = 2.640,00 €. Daraus ergibt sich eine Nachzahlung von 206,40 €,
> die wir bis zum 15. Januar 2027 auf das bekannte Konto (IBAN DE00 1234 5678 9012 3456 78) zu überweisen bitten.
> Aufgrund der gestiegenen Energiepreise passen wir Ihre monatliche Vorauszahlung ab Februar 2027 auf 245,00 € an.
> Einwände gegen die Abrechnung können Sie innerhalb von zwölf Monaten nach Zugang schriftlich erheben. Belege können
> nach Terminvereinbarung in unserem Büro eingesehen werden.
> Mit freundlichen Grüßen
> i. A. Petra Kranich
> ---

**Reference (for the judge):** Heizung und Warmwasser 1.512,30 €, ca. 53 % von 2.846,40 €.

### Answer `fe164d`

## Größter Kostenposten: Heizung und Warmwasser

Der größte Einzelkostenposten ist **Heizung und Warmwasser** mit **1.512,30 €**.

Das entspricht **53,1 %** der Gesamtkosten von 2.846,40 €:

$$\frac{1.512{,}30}{2.846{,}40} \approx 53{,}1\,\%$$

Damit macht dieser Posten mehr als die Hälfte der gesamten umlagefähigen Kosten aus.

Score: __ / 5   Notes:

### Answer `e2cd9c`

Der größte Kostenposten ist die **Heizung und Warmwasser** mit 1.512,30 €.

Dies entspricht **53,13 %** der Gesamtkosten (2.846,40 €).

Score: __ / 5   Notes:

### Answer `2493d1`

Der größte Kostenposten ist **Heizung und Warmwasser** mit **1.512,30 €**.
Er macht **53,1 %** der Gesamtkosten (2.846,40 €) aus.

Score: __ / 5   Notes:

### Answer `a249a1`

Der größte Kostenposten ist **Heizung und Warmwasser** mit **1.512,30 €**.

Dieser Betrag macht ca. **53,13 %** der Gesamtkosten (2.846,40 €) aus.

Score: __ / 5   Notes:

### Answer `0cc00d`

Der größte Kostenposten ist **Heizung und Warmwasser** mit **1.512,30 €**.

Er macht **53,1 %** der Gesamtkosten von 2.846,40 € aus.

(1.512,30 / 2.846,40 ≈ 0,531 oder 53,1 %)

Score: __ / 5   Notes:

### Answer `5a6132`

## Größter Kostenposten

**Heizung und Warmwasser** mit **1.512,30 €** ist der größte Kostenposten.

### Anteil an der Gesamtkosten

Der größte Posten macht **53,18 %** der Gesamtkosten aus:

$$\frac{1.512{,}30}{2.846{,}40} \times 100 = 53{,}18\ \%$$

Er über die Hälfte der gesamten umlagefähigen Kosten.

Score: __ / 5   Notes:

## doc04 (document)

**Prompt:**

> Fasse die Rechnung kurz zusammen: Wer, was, wie viel, bis wann zahlen?
>
> ---
> Elektro Vogt Meisterbetrieb · Gewerbestraße 3 · 34123 Kassel · USt-IdNr. DE000000000
> Rechnung Nr. 2026-1187 · Rechnungsdatum 28.11.2026 · Leistungsdatum 24.11.2026
> Kunde: Alex Berger, Ahornweg 7, 34119 Kassel
>
> Pos. 1  Fehlersuche Stromkreis Küche, Austausch defekter FI-Schutzschalter      1 Std.   68,00 €
> Pos. 2  FI/LS-Schalter 40 A, Typ A                                             1 Stk.   89,50 €
> Pos. 3  Montage zusätzliche Steckdose Arbeitsplatte, inkl. Material             1 Stk.  112,00 €
> Pos. 4  Anfahrtspauschale                                                       1        35,00 €
> Zwischensumme netto                                                                     304,50 €
> zzgl. 19 % MwSt.                                                                         57,86 €
> Rechnungsbetrag                                                                         362,36 €
> Davon Lohnanteil (Pos. 1, 3 anteilig 70,00 €, 4) brutto: 205,87 € – steuerlich als Handwerkerleistung absetzbar.
> Zahlbar innerhalb von 14 Tagen ohne Abzug. Bei Zahlung bis 05.12.2026 gewähren wir 2 % Skonto.
> ---

**Reference (for the judge):** Elektro Vogt, FI-Schalter getauscht + Steckdose, 362,36 € brutto, zahlbar in 14 Tagen (bis ca. 12.12.2026), 2 % Skonto bis 05.12.2026.

### Answer `b581b6`

**Rechnung Elektro Vogt – Zusammenfassung**

- **Wer:** Alex Berger an Elektro Vogt Meisterbetrieb, Kassel
- **Was:** Fehlersuche Stromkreis Küche, Austausch FI-Schutzschalter, Montage zusätzlicher Steckdose (inkl. Material), Anfahrt
- **Wie viel:** 362,36 € brutto (davon 205,87 € als Handwerkerleistung steuerlich absetzbar)
- **Bis wann:** Zahlungsziel 14 Tage; bei Zahlung bis **05.12.2026** gilt 2 % Skonto (dann 355,11 €).

Score: __ / 5   Notes:

### Answer `c33090`

**Rechnung Elektro Vogt – Zusammenfassung**

- **Wer:** Alex Berger, Ahornweg 7, Kassel
- **Was:** Fehlersuche und Reparatur im Stromkreis der Küche (FI-Schutzschalter, neue Steckdose)
- **Wie viel:** 362,36 € brutto (davon 205,87 € als Handwerkerleistung absetzbar)
- **Bis wann:** Innerhalb von 14 Tagen ohne Abzug; bei Zahlung bis **05.12.2026** gibt es 2 % Skonto.

Score: __ / 5   Notes:

### Answer `c5acfc`

**Wer:** Elektro Vogt Meisterbetrieb, Kassel
**Was:** Elektroarbeiten in der Küche (Fehlersuche, Austausch FI-Schalter, Montage Steckdose, Anfahrt)
**Wie viel:** 362,36 € (inkl. 19 % MwSt.)
**Bis wann:** Zahlbar innerhalb von 14 Tagen ab Rechnungsdatum (28.11.2026), spätestens bis 05.12.2026 mit 2 % Skonto.

Score: __ / 5   Notes:

### Answer `a8c8f7`

**Wer:** Elektro Vogt Meisterbetrieb, Kassel
**Was:** Elektrische Reparatur und Installation (Fehlersuche, FI-Schalter, Steckdose, Anfahrt)
**Wie viel:** 362,36 € brutto (304,50 € netto + 19 % MwSt.)
**Bis wann:** Zahlbar innerhalb von 14 Tagen ab Rechnungsdatum (28.11.2026)
→ **Mit Skonto (2 %):** 355,11 € bis 05.12.2026
→ **Lohnanteil (steuerlich absetzbar):** 205,87 € brutto

Score: __ / 5   Notes:

### Answer `df0326`

Hier ist die Zusammenfassung der Rechnung:

*   **Wer:** Alex Berger (Kunde) zahlt an Elektro Vogt Meisterbetrieb.
*   **Was:** Elektroarbeiten (Fehlersuche, FI-Schalter Austausch, Steckdosenmontage und Anfahrt).
*   **Wie viel:** 362,36 € (Brutto).
*   **Bis wann:** Innerhalb von 14 Tagen (bis zum 12.12.2026). Bei Zahlung bis zum 05.12.2026 gibt es 2 % Skonto.

Score: __ / 5   Notes:

### Answer `0c993b`

**Auftraggeber:** Alex Berger
**Leistungsgeber:** Elektro Vogt Meisterbetrieb
**Leistungsgegenstand:** Fehlersuche, Austausch FI-Schutzschalter, Montage Steckdose, Anfahrtspauschale
**Rechnungsbetrag:** 362,36 € (inkl. 19 % MwSt.)
**Fälligkeitsfrist:** Bis zum 12.12.2026 (14 Tage nach Rechnungsdatum 28.11.2026)
**Skonto:** 2 % (bis 05.12.2026)

Score: __ / 5   Notes:

## doc05 (document)

**Prompt:**

> Wie viel zahle ich, wenn ich mit Skonto zahle? Und ist das heute noch möglich, wenn heute der 13. Dezember 2026 ist?
>
> ---
> Elektro Vogt Meisterbetrieb · Gewerbestraße 3 · 34123 Kassel · USt-IdNr. DE000000000
> Rechnung Nr. 2026-1187 · Rechnungsdatum 28.11.2026 · Leistungsdatum 24.11.2026
> Kunde: Alex Berger, Ahornweg 7, 34119 Kassel
>
> Pos. 1  Fehlersuche Stromkreis Küche, Austausch defekter FI-Schutzschalter      1 Std.   68,00 €
> Pos. 2  FI/LS-Schalter 40 A, Typ A                                             1 Stk.   89,50 €
> Pos. 3  Montage zusätzliche Steckdose Arbeitsplatte, inkl. Material             1 Stk.  112,00 €
> Pos. 4  Anfahrtspauschale                                                       1        35,00 €
> Zwischensumme netto                                                                     304,50 €
> zzgl. 19 % MwSt.                                                                         57,86 €
> Rechnungsbetrag                                                                         362,36 €
> Davon Lohnanteil (Pos. 1, 3 anteilig 70,00 €, 4) brutto: 205,87 € – steuerlich als Handwerkerleistung absetzbar.
> Zahlbar innerhalb von 14 Tagen ohne Abzug. Bei Zahlung bis 05.12.2026 gewähren wir 2 % Skonto.
> ---

**Reference (for the judge):** 362,36 € × 0,98 = 355,11 €; Skonto nur bis 05.12.2026, also nicht mehr möglich.

### Answer `2f39bc`

Der Rechnungsbetrag beträgt **362,36 €**.

Bei Zahlung bis zum 05.12.2026 erhalten Sie einen **2 % Skonto**.
Das entspricht einem Rabatt von ca. 7,25 €.
Der zu zahlende Betrag wäre also **355,11 €**.

Da heute der 13.12.2026 ist, ist der Skontofrist abgelaufen. Der vollen Rechnungsbetrag von **362,36 €** sind Sie verpflichtet.

Score: __ / 5   Notes:

### Answer `a31ab1`

**Betrag bei Skontozahlung:**
Der Rechnungsbetrag beträgt 362,36 €. Bei einem Skonto von 2 % ergibt sich ein Abzug von 7,25 €.
Sie zahlen somit **355,11 €**.

**Möglichkeit der Skontozahlung:**
Nein, eine Skontozahlung ist heute (13.12.2026) nicht mehr möglich. Die Frist für den Skontoabzug endete bereits am **05.12.2026**.

Score: __ / 5   Notes:

### Answer `3cb9b3`

Wenn du mit Skonto zahlst, zahlst du **355,11 €** (362,36 € – 2 % = 355,11 €).

**Ja, das ist heute (13. Dezember 2026) noch möglich**, da der Skontofristenende **05.12.2026** war.
**Der Skontofrist ist bereits abgelaufen.**

Du kannst den Betrag **bis zum 05.12.2026** mit 2 % Skonto zahlen.
Nach diesem Datum ist der Skonto nicht mehr gültig.

Wenn du den Betrag jetzt zahlt, zahlst du den vollen Betrag von **362,36 €**.

Score: __ / 5   Notes:

### Answer `5b8403`

## Skonto-Berechnung

Der Rechnungsbetrag beträgt **362,36 €**.

Bei 2 % Skonto:

| | Betrag |
|---|---|
| Rechnungsbetrag | 362,36 € |
| − 2 % Skonto | −7,25 € |
| **Zahlungsbetrag mit Skonto** | **355,11 €** |

## Ist das heute noch möglich?

**Nein.** Die Rechnung sieht einen Zahlungszeitraum bis zum **05.12.2026** für die Skontozahlung vor. Heute ist der 13.12.2026 – diese Frist ist bereits **8 Tage abgelaufen**.

Der Rechnungsbetrag von 362,36 € wäre zudem ebenfalls bereits überfällig, da er „innerhalb von 14 Tagen" nach dem 28.11.2026 fällig war (Fristende: 12.12.2026). Es wird also time of the essence.

Score: __ / 5   Notes:

### Answer `4f39cf`

## Skonto-Berechnung

Der Skonto ist **2 %** auf den Rechnungsbetrag von **362,36 €**.

**2 % × 362,36 € = 7,25 € (gerundet)**

Mit Skonto zahlen Sie also:

**362,36 € − 7,25 € = 355,11 €**

## Ist das heute noch möglich?

Nein. Die Rechnung gibt eine Frist von **14 Tagen** ab Rechnungsdatum (28.11.2026), was den **12. Dezember 2026** als Zahlungsfrist ergibt. Der Skonto ist additionally nur bis **05.12.2026** gewährt.

Heute ist der **13. Dezember 2026** – dieser ist nach der Skonto-Frist (05.12.2026) und auch nach der 14-Tage-Frist (12.12.2026). **Der Skonto ist nicht mehr möglich.** Sie zahlen den vollen Betrag von 362,36 €.

Score: __ / 5   Notes:

### Answer `c191d9`

Wenn du mit Skonto zahlst, zahlst du **355,11 €** (362,36 € – 2 % Skonto).

**Ja, das ist heute (13. Dezember 2026) noch möglich**, da der Skontofristenende (05.12.2026) bereits vorbei ist. **Skonto ist nur bis zum 05.12.2026 gültig** – danach ist es nicht mehr anwendbar.

Du musst also den vollen Rechnungsbetrag von **362,36 €** zahlen.

Score: __ / 5   Notes:

## doc06 (document)

**Prompt:**

> Welchen Betrag kann ich als Handwerkerleistung steuerlich geltend machen, und wie viel Steuerermäßigung bringt das ungefähr (20 % der Lohnkosten)?
>
> ---
> Elektro Vogt Meisterbetrieb · Gewerbestraße 3 · 34123 Kassel · USt-IdNr. DE000000000
> Rechnung Nr. 2026-1187 · Rechnungsdatum 28.11.2026 · Leistungsdatum 24.11.2026
> Kunde: Alex Berger, Ahornweg 7, 34119 Kassel
>
> Pos. 1  Fehlersuche Stromkreis Küche, Austausch defekter FI-Schutzschalter      1 Std.   68,00 €
> Pos. 2  FI/LS-Schalter 40 A, Typ A                                             1 Stk.   89,50 €
> Pos. 3  Montage zusätzliche Steckdose Arbeitsplatte, inkl. Material             1 Stk.  112,00 €
> Pos. 4  Anfahrtspauschale                                                       1        35,00 €
> Zwischensumme netto                                                                     304,50 €
> zzgl. 19 % MwSt.                                                                         57,86 €
> Rechnungsbetrag                                                                         362,36 €
> Davon Lohnanteil (Pos. 1, 3 anteilig 70,00 €, 4) brutto: 205,87 € – steuerlich als Handwerkerleistung absetzbar.
> Zahlbar innerhalb von 14 Tagen ohne Abzug. Bei Zahlung bis 05.12.2026 gewähren wir 2 % Skonto.
> ---

**Reference (for the judge):** 205,87 € Lohnanteil brutto (173,00 € netto + 19 %); Ermäßigung ca. 41,17 €.

### Answer `bd239e`

Hier sind die Berechnungen basierend auf Ihrer Rechnung:

**Absetzbarer Betrag:**
Sie können den Lohnanteil von **205,87 €** steuerlich geltend machen.

**Ungefähre Steuerermäßigung:**
Bei einer angenommenen Steuerersparnis von 20 % der Lohnkosten ergibt sich:
205,87 € × 0,20 = **ca. 41,17 €**

*Hinweis: Die tatsächliche Ersparnis hängt von Ihrem persönlichen Steuersatz ab.*

Score: __ / 5   Notes:

### Answer `933990`

## Steuerliche Absetzbarkeit der Handwerkerleistung

Laut der Rechnung ist der **Lohnanteil** der Handwerkerleistung mit **205,87 € brutto** angegeben.

### Steuerermäßigung (20 %)

| | Betrag |
|---|---|
| Absetzbarer Lohnanteil | **205,87 €** |
| Steuerermäßigung (20 %) | **41,17 €** |

### Hinweise

- Die **20 %** werden direkt von der Steuer (Einkommensteuer) abgezogen, nicht von der Rechnung.
- Es gilt die **Steuerermäßigung**, nicht ein Steuerabzug – der Handwerker muss also nicht als Steueragent agieren.
- Die Voraussetzungen: Die Leistung muss in der eigenen Wohnung erbracht werden (hier: Ahornweg 7, Kassel – passt).
- **Materialkosten** (Pos. 2, der Schalter selbst) sind **nicht** Teil der absetzbaren Handwerkerleistung – nur der reine Lohnanteil.

### Ergebnis

Von der Rechnungssumme **362,36 €** sind **205,87 € als Handwerkerleistung absetzbar**, was eine Steuerersparnis von ca. **41,17 €** bedeutet.

Score: __ / 5   Notes:

### Answer `8b3f0c`

Als Handwerkerleistung kannst du **205,87 € brutto** steuerlich absetzen (als Geschäftsaufwand).

Da du **20 % der Lohnkosten** als Steuerermäßigung annehmen kannst, ergibt das:

**20 % von 205,87 € = 41,17 € Steuerersparnis.**

*(Hinweis: Die Steuerermäßigung gilt nur, wenn die Leistung tatsächlich als Geschäftsaufwand geltend gemacht wird – z. B. bei Selbstständigen oder Freiberuflern. Bei Arbeitnehmern ist dies in der Regel nicht möglich.)*

Score: __ / 5   Notes:

### Answer `1d0909`

Als Handwerkerleistung kannst du **205,87 € brutto** steuerlich absetzen (als Betriebsausgaben im Rahmen deines Gewerbebetriebs).

Da du **20 % der Lohnkosten** als Steuerermäßigung anstrebst, ergibt sich:

> **20 % von 205,87 € = 41,17 € Steuerermäßigung**

*(Hinweis: Die tatsächliche Steuerermäßigung hängt von deiner Steuerklasse und deinem Einkommen ab. Die 20 %-Regel ist eine vereinfachte Schätzung – bei höherem Einkommen oder anderen Einkommensarten kann die tatsächliche Steuerersparnis geringer sein.)*

**Fazit:**
→ **Absetzbar: 205,87 €**
→ **Geschätzte Steuerersparnis: 41,17 €**

*Für eine genaue Berechnung empfehle ich, die Rechnung bei deinem Steuerberater abzustellen.*

Score: __ / 5   Notes:

### Answer `aa55ac`

# Steuerliche Absetzbarkeit der Handwerkerleistung

## Auf der Rechnung ausgewiesener Lohnanteil

Laut Rechnung beträgt der **Lohnanteil (brutto)**:

| Position | Betrag |
|---|---|
| Pos. 1 – Fehlersuche (1 Std.) | 68,00 € |
| Pos. 3 – Lohnanteil (70 % von 112,00 €) | 78,40 € |
| Pos. 4 – Anfahrtspauschale | 35,00 € |
| **Summe netto** | **181,40 €** |
| + 19 % MwSt. | 34,47 € |
| **Lohnanteil brutto** | **205,87 €** |

## Steuerermäßigung nach § 35a EStG

Die **Steuerermäßigung beträgt 20 %** des absetzbaren Betrags (inkl. MwSt.):

> **205,87 € × 20 % = 41,17 €**

Dieser Betrag wird **direkt von der Steuerschuld abgezogen** (nicht nur vom zu versteuernden Einkommen abgesetzt).

## Voraussetzungen

- Rechnung liegt vor (✓)
- Zahlung per **überweisungsbarem Mittel** (

Score: __ / 5   Notes:

### Answer `238ee4`

Basierend auf der Rechnung können Sie **205,87 €** als Handwerkerleistung (Lohnkosten) absetzen.

Die Steuerermäßigung beträgt bei 20 % des absetzbaren Betrags ca. **41,17 €**.

*Hinweis: Dies ist eine grobe Schätzung. Der tatsächliche Steuervorteil hängt von Ihrem persönlichen Steuersatz und der Höhe Ihrer sonstigen Einkünfte ab.*

Score: __ / 5   Notes:

## doc07 (document)

**Prompt:**

> Fasse den Elternbrief in Stichpunkten mit allen Terminen zusammen.
>
> ---
> Gesamtschule Am Park · Kassel
> Elternbrief Klasse 6b · 8. Dezember 2026
>
> Liebe Eltern,
> am Donnerstag, 17. Dezember, findet unser Weihnachtskonzert in der Aula statt (Beginn 18:00 Uhr, Einlass 17:30 Uhr).
> Die Kinder der 6b singen zwei Lieder und sollen bitte um 17:00 Uhr in Raum 112 sein, dunkle Kleidung tragen und eine
> Trinkflasche mitbringen. Für das Buffet bitten wir um Kuchen- oder Salatspenden; bitte tragen Sie sich bis Montag,
> 14. Dezember, in die Liste im Klassenchat ein. Am Freitag, 18. Dezember, endet der Unterricht nach der 4. Stunde
> (11:20 Uhr); die Ferienbetreuung beginnt am 21. Dezember. Der Unterricht beginnt wieder am Montag, 4. Januar 2027.
> Bitte geben Sie bis zum 16. Dezember den unterschriebenen Abschnitt für die Wintersportwoche im Februar ab (Eigenanteil 185 €).
> Herzliche Grüße, Ihr Klassenteam 6b, Frau Demir und Herr Hoffmann
> ---

**Reference (for the judge):** 17.12. Konzert 18:00 (Kinder 17:00 Raum 112, dunkle Kleidung, Trinkflasche); Buffet-Liste bis 14.12.; 18.12. Schluss 11:20; Betreuung ab 21.12.; Schule wieder 04.01.2027; Abschnitt Wintersportwoche bis 16.12., 185 €.

### Answer `d05eeb`

Hier sind die Termine aus dem Elternbrief:

*   **Montag, 14. Dezember:** Frist für die Eintragung in die Liste für Buffet-Spenden (Kuchen/Salat).
*   **Donnerstag, 17. Dezember:**
    *   **17:00 Uhr:** Treffpunkt der Kinder der 6b in Raum 112 (dunkle Kleidung, Trinkflasche mitbringen).
    *   **17:30 Uhr:** Einlass zum Weihnachtskonzert.
    *   **18:00 Uhr:** Beginn des Weihnachtskonzerts in der Aula.
*   **Freitag, 18. Dezember:** Unterrichtsende nach der 4. Stunde (11:20 Uhr).
*   **Bis Freitag, 16. Dezember:** Abgabe des unterschriebenen Abschnitts für die Wintersportwoche (Eigenanteil 185 €).
*   **Montag, 21. Dezember:** Beginn der Ferienbetreuung.
*   **Montag, 4. Januar 2027:** Unterrichtsbeginn nach den Ferien.

Score: __ / 5   Notes:

### Answer `97c677`

*   **Weihnachtskonzert:** Donnerstag, 17. Dezember 2026, 18:00 Uhr (Aula).
    *   Kinder müssen um 17:00 Uhr in Raum 112 sein (dunkle Kleidung, Trinkflasche).
    *   Spenden für Buffet (Kuchen/Salat) bis Montag, 14. Dezember 2026, im Klassenchat anmelden.
*   **Unterrichtsende:** Freitag, 18. Dezember 2026, nach der 4. Stunde (11:20 Uhr).
*   **Ferienbetreuung:** Beginnt am 21. Dezember 2026.
*   **Neuer Schulbeginn:** Montag, 4. Januar 2027.
*   **Wintersportwoche:** Unterschrift des Abschnitts bis 16. Dezember 2026 abgeben (Eigenanteil 185 €).

Score: __ / 5   Notes:

### Answer `212f51`

**Stichpunkte Elternbrief Klasse 6b – 8. Dezember 2026:**

- **Weihnachtskonzert**:
  - **Datum**: Donnerstag, 17. Dezember 2026
  - **Beginn**: 18:00 Uhr (Einlass 17:30 Uhr)
  - **Kinder 6b**:
    - Treffpunkt: 17:00 Uhr, Raum 112
    - Kleidung: dunkle Kleidung
    - Mitbringen: Trinkflasche
  - **Buffet**: Kuchen- oder Salatspenden – bitte bis **Montag, 14. Dezember** in Klassenchat anmelden.

- **Unterrichtsende & Ferienbetreuung**:
  - **Freitag, 18. Dezember**: Unterricht endet nach 4. Stunde (11:20 Uhr)
  - **Ferienbetreuung**: Beginnt **21. Dezember**
  - **Neuer Unterrichtsbeginn**: **Montag, 4. Januar 2027**

- **Wintersportwoche Februar 2027**:
  - Bitte bis **16. Dezember** den unterschriebenen Abschnitt

Score: __ / 5   Notes:

### Answer `d5b788`

## Termine im Überblick – Elternbrief Klasse 6b

- **Montag, 14. Dezember 2026:** Anmeldung für Kuchen- oder Salatspenden (Buffet) im Klassenchat
- **Mittwoch, 16. Dezember 2026:** Abgabe des unterschriebenen Abschnitts für die Wintersportwoche (Eigenanteil 185 €)
- **Donnerstag, 17. Dezember 2026:**
  - 17:00 Uhr – Treffen der Kinder in Raum 112 (dunkle Kleidung, Trinkflasche mitbringen)
  - 17:30 Uhr – Einlass
  - 18:00 Uhr – Weihnachtskonzert in der Aula
- **Freitag, 18. Dezember 2026:** Unterrichtsende nach der 4. Stunde (11:20 Uhr)
- **Montag, 21. Dezember 2026:** Beginn der Ferienbetreuung
- **Montag, 4. Januar 2027:** Unterrichtsbeginn nach den Ferien
- **Februar 2027:** Wintersportwoche (Datum noch offen)

Score: __ / 5   Notes:

### Answer `901853`

**Stichpunkte Elternbrief Klasse 6b – 8. Dezember 2026:**

- **Weihnachtskonzert**:
  - **Datum**: Donnerstag, 17. Dezember 2026
  - **Beginn**: 18:00 Uhr (Einlass 17:30 Uhr)
  - **Kinder der 6b**:
    - Treffpunkt: 17:00 Uhr, Raum 112
    - Kleidung: dunkle Kleidung
    - Mitbringen: Trinkflasche
    - Lieder: 2 Stück singen

- **Buffet**:
  - Spenden: Kuchen oder Salat
  - **Deadline zur Anmeldung**: Montag, 14. Dezember 2026 (via Klassenchat)

- **Ferien & Unterricht**:
  - **Ende Unterricht**: Freitag, 18. Dezember 2026, 11:20 Uhr (4. Stunde)
  - **Ferienbetreuung**: Beginn 21. Dezember 2026
  - **Neuer Unterrichtsbeginn**: Montag, 4. Januar 2027

- **Wintersportwoche (

Score: __ / 5   Notes:

### Answer `d2e065`

# Elternbrief Klasse 6b – Zusammenfassung

- **Weihnachtskonzert:** Donnerstag, 17. Dezember 2026, in der Aula, Einlass um 17:30 Uhr, Beginn um 18:00 Uhr. Die Kinder der 6b singen zwei Lieder und sollen um 17:00 Uhr in Raum 112 sein (dunkle Kleidung, Trinkflasche mitbringen).
- **Buffet-Spenden:** Bitte um Kuchen- oder Salatspenden; Eintragung in die Liste im Klassenchat bis Montag, 14. Dezember 2026.
- **Ende des Unterrichts:** Freitag, 18. Dezember 2026, nach der 4. Stunde um 11:20 Uhr.
- **Ferienbetreuung:** Beginn am 21. Dezember 2026.
- **Wintersportwoche (Februar):** Unterschriebener Abschnitt bitte bis 16. Dezember 2026 abgeben, Eigenanteil 185 €.
- **Wiederbeginn des Unterrichts:** Montag, 4. Januar 2027.

Score: __ / 5   Notes:

## doc08 (document)

**Prompt:**

> Was muss mein Kind zum Konzert mitbringen oder beachten, und wann muss es wo sein?
>
> ---
> Gesamtschule Am Park · Kassel
> Elternbrief Klasse 6b · 8. Dezember 2026
>
> Liebe Eltern,
> am Donnerstag, 17. Dezember, findet unser Weihnachtskonzert in der Aula statt (Beginn 18:00 Uhr, Einlass 17:30 Uhr).
> Die Kinder der 6b singen zwei Lieder und sollen bitte um 17:00 Uhr in Raum 112 sein, dunkle Kleidung tragen und eine
> Trinkflasche mitbringen. Für das Buffet bitten wir um Kuchen- oder Salatspenden; bitte tragen Sie sich bis Montag,
> 14. Dezember, in die Liste im Klassenchat ein. Am Freitag, 18. Dezember, endet der Unterricht nach der 4. Stunde
> (11:20 Uhr); die Ferienbetreuung beginnt am 21. Dezember. Der Unterricht beginnt wieder am Montag, 4. Januar 2027.
> Bitte geben Sie bis zum 16. Dezember den unterschriebenen Abschnitt für die Wintersportwoche im Februar ab (Eigenanteil 185 €).
> Herzliche Grüße, Ihr Klassenteam 6b, Frau Demir und Herr Hoffmann
> ---

**Reference (for the judge):** 17:00 Uhr in Raum 112, dunkle Kleidung, Trinkflasche.

### Answer `1f024e`

Dein Kind muss zum Konzert:

- **um 17:00 Uhr** in **Raum 112** sein
- **dunkle Kleidung** tragen
- **eine Trinkflasche** mitbringen

**Konzert:**
- **Donnerstag, 17. Dezember 2026**
- **Einlass: 17:30 Uhr**
- **Beginn: 18:00 Uhr** (Aula)

Weitere Infos:
- **Buffet-Spenden** bitte bis **Montag, 14. Dezember** im Klassenchat anmelden.
- **Unterricht am Freitag, 18. Dezember** endet um 11:20 Uhr.
- **Wintersportwoche im Februar**: Bitte bis **16. Dezember** den unterschriebenen Abschnitt abgeben (Eigenanteil 185 €).

Score: __ / 5   Notes:

### Answer `f15a72`

Hier sind die wichtigsten Punkte für das Konzert:

*   **Wo und wann sein:**
    *   **Konzert:** Aula, Beginn 18:00 Uhr (Einlass 17:30 Uhr).
    *   **Vorbereitung:** Raum 112, **17:00 Uhr**.
*   **Was mitbringen:**
    *   Dunkle Kleidung.
    *   Eine Trinkflasche.
*   **Sonstiges:**
    *   Kuchen- oder Salatspenden für das Buffet (Spende bis 14.12. im Klassenchat anmelden).

Score: __ / 5   Notes:

### Answer `7c3e40`

Dein Kind muss zum Weihnachtskonzert am **Donnerstag, 17. Dezember, 17:00 Uhr** in **Raum 112** sein.
Dort muss es **dunkle Kleidung** tragen und eine **Trinkflasche** mitbringen.
**Einlass** ist ab 17:30 Uhr, **Beginn** des Konzerts ist 18:00 Uhr.

Zusätzlich:
- Am **Freitag, 18. Dezember**, endet der Unterricht um **11:20 Uhr**.
- Für das Buffet: Kuchen- oder Salatspenden bitte bis **Montag, 14. Dezember**, im Klassenchat anmelden.

Weitere Infos:
- Wintersportwoche im Februar: Bitte bis **16. Dezember** den unterschriebenen Abschnitt abgeben (Eigenanteil 185 €).
- Ferienbetreuung startet am **21. Dezember**.
- Unterricht beginnt wieder am **Montag, 4. Januar 2027**.

Score: __ / 5   Notes:

### Answer `022b22`

**Zum Weihnachtskonzert am 17. Dezember:**

- **Anwesenheitszeit:** Das Kind soll **um 17:00 Uhr in Raum 112** sein.
- **Kleidung:** Bitte **dunkle Kleidung** tragen.
- **Mitbringen:** Eine **Trinkflasche** mitbringen.
- **Einlass in die Aula:** 17:30 Uhr, **Beginn: 18:00 Uhr**.

**Zusätzlich (falls noch nicht erledigt):**

- **Kuchen- oder Salatspende** für das Buffet: Bis **Montag, 14. Dezember** im Klassenchat eintragen.
- **Unterschriebener Abschnitt** für die Wintersportwoche (Eigenanteil 185 €): Bis **16. Dezember** abgeben.

Score: __ / 5   Notes:

### Answer `911789`

**Für das Weihnachtskonzert am Donnerstag, 17. Dezember 2026:**

- **Zeitpunkte:** Einlass um **17:30 Uhr**, Konzertbeginn um **18:00 Uhr** in der Aula. Die Kinder der 6b sollen um **17:00 Uhr** in **Raum 112** sein.
- **Kleidung:** **Dunkle Kleidung** tragen.
- **Mitbringen:** Eine **Trinkflasche**.

Score: __ / 5   Notes:

### Answer `776e9e`

Hier sind die Informationen für Ihr Kind:

**Termine und Orte:**
*   **Ankunft:** Donnerstag, 17. Dezember, um **17:00 Uhr**.
*   **Ort:** Raum 112.
*   **Konzertbeginn:** 18:00 Uhr in der Aula (Einlass ab 17:30 Uhr).

**Mitzubringen / Zu beachten:**
*   **Kleidung:** Dunkle Kleidung.
*   **Gegenstand:** Eine Trinkflasche.

**Zusätzliche Aufgaben für Eltern:**
*   **Buffet:** Bis zum 14. Dezember in den Klassenchat eintragen, ob Sie Kuchen oder Salat spenden.
*   **Wintersportwoche:** Den unterschriebenen Abschnitt bis zum 16. Dezember abgeben (Eigenanteil 185 €).

Score: __ / 5   Notes:

## qa01 (everyday)

**Prompt:**

> Wie lange muss ein Ei kochen, damit es wachsweich ist?

**Reference (for the judge):** ca. 6–7 Minuten (Größe M, ab kochendem Wasser).

### Answer `37c86e`

Ein Ei wird nach etwa 6 Minuten Kochzeit wachsweich. Die genaue Dauer hängt jedoch von der Größe des Eis und der Hitzeintensität ab.

Score: __ / 5   Notes:

### Answer `873884`

Ein wachsweiches Ei wird etwa drei bis vier Minuten in kochendem Wasser gekocht. Danach das Ei sofort in kaltes Wasser legen, damit der Garvorgang gestoppt wird. So bleibt das Eiweiß leicht gestockt, während das Dotter noch flüssig ist.

Score: __ / 5   Notes:

### Answer `de67fd`

Ein Ei muss etwa 4 bis 5 Minuten gekocht werden, um wachsweich zu sein. Danach kannst du es vorsichtig aus dem Wasser nehmen und es genießen.

Score: __ / 5   Notes:

### Answer `a306cd`

Ein wachsweiches Ei wird am besten in etwa vier bis fünf Minuten in kochendes Wasser gegart. Danach sollte man es direkt in kaltes Wasser legen, damit das Garen stoppt und das Ei leichter zu schälen ist.

Score: __ / 5   Notes:

### Answer `eea138`

Ein Ei muss etwa 4 bis 5 Minuten gekocht werden, damit es wachsweich ist. Dabei wird es noch nicht hart, sondern bleibt weich und leicht zu schälen.

Score: __ / 5   Notes:

### Answer `fcef53`

Um ein wachsweiches Ei zu erhalten, solltest du es etwa 6 bis 7 Minuten in kochendem Wasser garen. Das Eigelb sollte in diesem Zeitraum noch leicht flüssig oder cremig sein, während das Eiweiß bereits fest ist.

Score: __ / 5   Notes:

## qa02 (everyday)

**Prompt:**

> Was ist der Unterschied zwischen Brutto und Netto beim Gehalt?

**Reference (for the judge):** Brutto vor Abzug von Steuern und Sozialabgaben, Netto ausgezahlter Betrag.

### Answer `81f5f9`

Das Bruttogehalt ist der Betrag, den du vor Abzug von Steuern und Sozialversicherungsbeiträgen verdienst. Das Nettogehalt ist der Betrag, der tatsächlich auf deinem Konto ankommt, nachdem alle Abzüge bereits abgezogen wurden. Der Unterschied zwischen beiden Werten entspricht den Kosten für Steuern, Krankenversicherung, Rentenversicherung und Arbeitslosenversicherung.

Score: __ / 5   Notes:

### Answer `6ba198`

Das Brutto ist der Gesamtbetrag, den Sie vor Abzug von Steuern und Sozialabgaben erhalten, während das Netto der tatsächliche Betrag ist, den Sie nach diesen Abzügen auf Ihrem Konto haben. Der Unterschied entsteht durch die Abführung von Einkommensteuer sowie Beiträgen zur Sozialversicherung wie Rente, Kranken- und Pflegeversicherung.

Score: __ / 5   Notes:

### Answer `e2357b`

Brutto ist dein Gehalt vor dem Abzug von Steuern, Sozialversicherungsbeiträgen und anderen Abzügen wie zum Beispiel zur Kirchensteuer. Netto ist der Betrag, der am Ende tatsächlich auf deinem Konto landet, also nach allen Abzügen. Die Differenz zwischen Brutto und Netto kann je nach Steuerklasse, Sozialabgaben und persönlichen Umständen erheblich sein.

Score: __ / 5   Notes:

### Answer `d7b345`

Brutto ist das Gesamtgehalt vor Steuern und Abgaben, während Netto das Endgehalt ist, das der Mitarbeiter tatsächlich erhalten. Netto ergibt sich aus Brutto, nachdem Steuern, Sozialversicherungsbeiträge und andere Abzüge vorgenommen wurden.

Score: __ / 5   Notes:

### Answer `8cb85f`

Brutto ist das Gehalt vor Abzug von Steuern und Abgaben, also der vertraglich vereinbarte Betrag. Netto ist das Gehalt nach allen deductions – das ist der Betrag, der tatsächlich auf das Konto überwiesen wird. Der Unterschied zwischen beiden ist die Summe von Lohnsteuer, Sozialabgaben und anderer Abgaben, die vom Bruttogehalt abgezogen werden.

Score: __ / 5   Notes:

### Answer `fd3873`

Brutto ist das Gesamtgehalt vor Steuern und Abgaben, während Netto das Endgehalt ist, das du tatsächlich beziehst, nachdem Steuern und Sozialversicherungsbeiträge abgezogen wurden.

Score: __ / 5   Notes:

## qa03 (everyday)

**Prompt:**

> Wie rechne ich 350 Grad Fahrenheit in Celsius um?

**Reference (for the judge):** (350−32)×5/9 ≈ 177 °C.

### Answer `ce0c79`

350 Grad Fahrenheit entsprechen etwa 177 Grad Celsius. Du rechnest das mit der Formel: °C = (°F - 32) × 5/9.

Score: __ / 5   Notes:

### Answer `8c91c1`

350 Grad Fahrenheit sind etwa 177 Grad Celsius. Du rechnest das mit der Formel: °C = (°F - 32) × 5/9.

Score: __ / 5   Notes:

### Answer `5eb111`

Um Fahrenheit in Celsius umzurechnen, nutzt du die Formel (F − 32) × 5/9. Für 350 °F ergibt das (350 − 32) × 5/9 = 318 × 5/9 = 176,7 °C, also rund 177 °C.

Score: __ / 5   Notes:

### Answer `984e75`

Um von Fahrenheit in Celsius umzurechnen, subtrahieren Sie 32 und multiplizieren das Ergebnis mit 5/9. Bei 350 Grad Fahrenheit ergibt dies etwa 176,67 Grad Celsius.

Score: __ / 5   Notes:

### Answer `661310`

Um 350 Grad Fahrenheit in Celsius umzurechnen, subtrahierst du 32 von dem Fahrenheit-Wert und multiplizierst das Ergebnis mit 5, dann teilst du es durch 9. Bei 350 Grad Fahrenheit ergibt diese Rechnung genau 176,67 Grad Celsius.

Score: __ / 5   Notes:

### Answer `c0dcbc`

Um Fahrenheit in Celsius umzurechnen, nutzt du die Formel: (Fahrenheit minus 32) mal 5/9. Also rechnest du (350 minus 32) mal 5/9, also 318 mal 5/9, was ungefähr 177 Grad Celsius ergibt.

Score: __ / 5   Notes:

## qa04 (everyday)

**Prompt:**

> Warum soll man im Winter stoßlüften statt die Fenster zu kippen?

**Reference (for the judge):** Schneller Luftaustausch, Wände kühlen nicht aus, weniger Energieverlust und Schimmelrisiko.

### Answer `b0cdd1`

Stoßlüften means opening the window fully for a few minutes, which quickly lets out cold, humid air and brings in fresh air without the room cooling down too much. If you leave the window tilted open for longer periods, the room loses significantly more heat, which increases your heating costs. So the recommendation is to open the window wide for about 5 minutes several times a day rather than keeping it tilted open for hours.

Score: __ / 5   Notes:

### Answer `d0c34c`

Beim Stoßlüften werden die Fenster vollständig geöffnet, sodass die Raumluft in wenigen Minuten komplett ausgetauscht wird, ohne dass die Wände und Möbel stark abkühlen. Gekippte Fenster hingegen kühlen die Wände über Stunden lang aus, was das Risiko für Schimmel begünstigt und Wärme kostet. Durch Stoßlüften bleibt die Wärme in den Wänden gespeichert und der Raum heizt sich nach dem Lüften schneller wieder auf.

Score: __ / 5   Notes:

### Answer `7f3ae1`

Im Winter sollte man stoßlüften, weil es effektiver ist, Schadstoffe wie CO₂, Feuchtigkeit und Schimmel zu reduzieren, als die Fenster nur leicht zu kippen. Stoßlüften bringt frische Luft und trocknet die Luft, was die Raumluftqualität verbessert und die Heizkosten senkt.

Score: __ / 5   Notes:

### Answer `8badb3`

Im Winter sollte man stoßlüften, weil es so effektiver ist, Schadstoffe wie CO₂ und Feuchtigkeit aus dem Raum zu entfernen, ohne viel Wärme zu verlieren. Kippen der Fenster würde zu viel Wärme entweichen lassen und die Heizkosten erhöhen.

Score: __ / 5   Notes:

### Answer `799a6f`

Stoßlüften sorgt für einen schnellen Luftaustausch, wodurch die Feuchtigkeit effektiv abgeführt wird, ohne die Wände auszukühlen. Im Gegensatz dazu führt das Kippen der Fenster zu einem ständigen Wärmeverlust und kann zu Schimmelbildung an den Fensterrahmen führen. Durch Stoßlüften bleibt die Bausubstanz trocken und die Wohnqualität wird verbessert.

Score: __ / 5   Notes:

### Answer `48796f`

Stoßlüften ist im Winter vorzuziehen, weil es durch das schnelle Öffnen und Schließen der Fenster mehr Wärme und Heizkosten spart als das langsame Kippen. Zudem verhindert das Stoßlüften, dass sich im Raum durch die ständige Zugluft von Kippscheiben ein unangenehmer Zug bildet.

Score: __ / 5   Notes:

## qa05 (everyday)

**Prompt:**

> Wann ist dieses Jahr der erste Advent gewesen, wenn Weihnachten 2026 auf einen Freitag fällt?

**Reference (for the judge):** 29. November 2026.

### Answer `3248de`

Wenn Weihnachten 2026 auf einen Freitag fällt, war der erste Advent am 2. November 2025.

Score: __ / 5   Notes:

### Answer `365b6c`

Wenn Weihnachten 2026 auf einen Freitag fällt, ist der erste Advent am Donnerstag, dem 26. November 2026. Der erste Advent liegt immer vier Sonntage vor dem ersten Weihnachtstag.

Score: __ / 5   Notes:

### Answer `6c8eff`

Der erste Advent im Jahr 2026 ist der 27. November, da der erste Adventsontag immer der letzte Sonntag vor dem ersten Adventsontag ist. Da Weihnachten 2026 auf einen Freitag fällt, ist der erste Adventsontag der 27. November 2026.

Score: __ / 5   Notes:

### Answer `242db1`

Der erste Advent 2026 fällt auf den 29. November 2026. Das ist der vierte Sonntag vor dem 25. Dezember, und da dieser Tag ein Sonntag ist, liegt Weihnachten tatsächlich auf einen Samstag, nicht auf einen Freitag – die Prämisse der Frage ist also nicht ganz korrekt.

Score: __ / 5   Notes:

### Answer `80e62a`

Wenn Weihnachten 2026 auf einen Freitag fällt, dann ist der erste Advent in diesem Jahr am 2. Dezember 2025 gewesen.

Score: __ / 5   Notes:

### Answer `06c165`

Wenn Weihnachten 2026 auf einen Freitag fällt, war der erste Advent am 27. November dieses Jahres. Der Advent ist die vierwöchige Zeit vor Weihnachten, die immer mit dem vierten Sonntag vor dem 1. Advent beginnt.

Score: __ / 5   Notes:

## qa06 (everyday)

**Prompt:**

> Nenne mir ein schnelles vegetarisches Abendessen mit Kartoffeln.

**Reference (for the judge):** z. B. Bratkartoffeln mit Spiegelei/Quark, Ofenkartoffeln mit Kräuterquark – plausibel, schnell, vegetarisch.

### Answer `e7b301`

Ein schnelles vegetarisches Abendessen mit Kartoffeln sind Ofen-Kartoffelecken mit Ofengemüse: Schneide die Kartoffeln in kleine Spalten, vermische sie mit Olivenöl, Paprikapulver und Knoblauch und backe sie zusammen mit Paprika, Zucchini und Zwiebeln etwa 30 bis 40 Minuten bei 200 Grad im Ofen. Dazu passt ein frischer Dip aus Joghurt und Kräutern.

Score: __ / 5   Notes:

### Answer `0aef08`

Probieren Sie ein schnelles Kartoffel-Pasta-Gemisch mit frischem Spinat und Tomaten, das Sie in wenigen Minuten zubereiten können. Fügen Sie dazu etwas Parmesan und frischen Kräutern für eine cremige und aromatische Note hinzu. Dieses Gericht ist nicht nur schnell, sondern auch sehr nahrhaft und perfekt für einen vegetarischen Abend.

Score: __ / 5   Notes:

### Answer `53f7e5`

Ein schnelles vegetarisches Abendessen mit Kartoffeln ist z.B. Kartoffelpüree mit Gemüse und einer einfachen Soße – du kannst es mit Erbsen, Zucchini oder Paprika kombinieren. Dazu passt ein Toast oder ein Salat.

Score: __ / 5   Notes:

### Answer `908de6`

Ein schnelles vegetarisches Abendessen mit Kartoffeln ist z. B. ein Kartoffelauflauf mit Gemüse und Käse – einfach backen, schnell und lecker.

Score: __ / 5   Notes:

### Answer `fcaa6e`

Ein schnelles vegetarisches Abendessen mit Kartoffeln ist ein Ofen-Kartoffelgratin mit Tomaten, Mozzarella und frischen Basilikum: Die Kartoffeln in dünnen Scheiben mit Tomaten und Käse schichten und ca. 40 Minuten bei 200 °C backen. Alternativ können Sie Kartoffeln kochen, zerdrücken und mit gebrütem Spinat, Knoblauch und Feta mischen – das ist in etwa 25 Minuten fertig.

Score: __ / 5   Notes:

### Answer `1c2e45`

Eine schnelle und leckere Option ist ein Kartoffel-Gulasch mit viel Paprika und Zwiebeln. Alternativ kannst du Bratkartoffeln mit Spiegelei und einem grünen Salat zubereiten. Beide Gerichte sind in weniger als 20 Minuten fertig.

Score: __ / 5   Notes:
