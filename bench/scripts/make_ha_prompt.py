"""Generate a realistic German Home Assistant Assist system prompt (~150 entities) as a fixture.
Format follows HA's LLM API prompt: instructions, then the exposed entities as YAML with names, domain, state,
areas and aliases. Deterministic (seeded) so every runtime gets the same prompt."""
import random, sys
random.seed(42)
areas = ["Wohnzimmer", "Küche", "Esszimmer", "Schlafzimmer", "Kinderzimmer Lena", "Kinderzimmer Tim", "Bad", "Gäste-WC",
         "Flur", "Arbeitszimmer", "Keller", "Hauswirtschaftsraum", "Garage", "Garten", "Terrasse", "Dachboden"]
ents = []
def add(domain, name, state, area, aliases=(), attrs=None):
    ents.append((domain, name, state, area, list(aliases), attrs or {}))
for a in areas:
    add("light", f"{a} Deckenlicht", random.choice(["on", "off"]), a, [f"Licht {a}", f"Deckenlampe {a}"],
        {"brightness": f"{random.randint(10, 100)}%"} if random.random() < .5 else None)
    if a not in ("Keller", "Garage", "Dachboden", "Gäste-WC"):
        add("sensor", f"{a} Temperatur", f"{random.uniform(17, 24):.1f} °C", a)
        add("sensor", f"{a} Luftfeuchtigkeit", f"{random.randint(35, 65)} %", a)
    if a in ("Wohnzimmer", "Küche", "Esszimmer", "Schlafzimmer", "Kinderzimmer Lena", "Kinderzimmer Tim", "Bad", "Arbeitszimmer"):
        add("climate", f"Heizung {a}", "heat", a, [f"Thermostat {a}"],
            {"current_temperature": f"{random.uniform(18, 23):.1f}", "temperature": random.choice([19, 20, 21, 22]), "hvac_modes": "off, heat, auto"})
    if a in ("Wohnzimmer", "Esszimmer", "Schlafzimmer", "Kinderzimmer Lena", "Kinderzimmer Tim", "Arbeitszimmer", "Küche"):
        add("cover", f"Rollladen {a}", random.choice(["open", "closed"]), a, [f"Jalousie {a}"], {"current_position": random.choice([0, 30, 50, 100])})
        add("binary_sensor", f"Fenster {a}", random.choice(["off", "off", "on"]), a, [], {"device_class": "window"})
for n, a in [("Stehlampe", "Wohnzimmer"), ("Leselampe", "Wohnzimmer"), ("TV-Hintergrundbeleuchtung", "Wohnzimmer"),
             ("Arbeitsplatte LED", "Küche"), ("Dunstabzugshaube Licht", "Küche"), ("Nachttischlampe links", "Schlafzimmer"),
             ("Nachttischlampe rechts", "Schlafzimmer"), ("Sternenhimmel", "Kinderzimmer Lena"), ("Schreibtischlampe", "Arbeitszimmer"),
             ("Spiegelschrank", "Bad"), ("Gartenwegbeleuchtung", "Garten"), ("Terrassenstrahler", "Terrasse"), ("Lichterkette", "Terrasse"),
             ("Weihnachtsbaum", "Wohnzimmer"), ("Treppenlicht", "Flur")]:
    add("light", n, random.choice(["on", "off"]), a)
for n, a in [("Kaffeemaschine", "Küche"), ("Wasserkocher", "Küche"), ("Waschmaschine", "Hauswirtschaftsraum"), ("Trockner", "Hauswirtschaftsraum"),
             ("Luftentfeuchter", "Keller"), ("Heizlüfter", "Bad"), ("Ventilator", "Schlafzimmer"), ("Monitor", "Arbeitszimmer"),
             ("Drucker", "Arbeitszimmer"), ("Teichpumpe", "Garten"), ("Rasensprenger", "Garten"), ("Garagentorantrieb Steckdose", "Garage"),
             ("Aquarium", "Wohnzimmer"), ("Spielekonsole", "Kinderzimmer Tim"), ("E-Bike Ladegerät", "Garage")]:
    add("switch", n, random.choice(["on", "off"]), a, [f"Steckdose {n}"])
    add("sensor", f"{n} Leistung", f"{random.choice([0, 0, 1.2, 4.5, 85, 1200, 2100])} W", a)
for n, a, s in [("Haustür", "Flur", "locked"), ("Terrassentür", "Terrasse", "unlocked"), ("Kellertür", "Keller", "locked"), ("Garagentür", "Garage", "locked")]:
    add("lock", n, s, a, [f"Schloss {n}"])
add("cover", "Garagentor", "closed", "Garage", ["Tor"])
add("cover", "Markise", "closed", "Terrasse")
for n, a, s in [("Bewegungsmelder Flur", "Flur", "off"), ("Bewegungsmelder Garten", "Garten", "on"), ("Rauchmelder Flur", "Flur", "off"),
                ("Rauchmelder Küche", "Küche", "off"), ("Wassermelder Keller", "Keller", "off"), ("Briefkasten", "Garten", "on"),
                ("Waschmaschine fertig", "Hauswirtschaftsraum", "on"), ("Haustür offen", "Flur", "off")]:
    add("binary_sensor", n, s, a)
for n, a, s in [("Wohnzimmer Lautsprecher", "Wohnzimmer", "playing"), ("Küche Radio", "Küche", "idle"), ("Fernseher", "Wohnzimmer", "off"),
                ("Bad Lautsprecher", "Bad", "paused"), ("Kinderzimmer Tonie-Box", "Kinderzimmer Lena", "idle")]:
    add("media_player", n, s, a, [], {"volume": f"{random.randint(10, 60)}%", "source": random.choice(["Spotify", "Radio Bob", "Deutschlandfunk", "TV"])} if s != "off" else None)
for n, s in [("Außentemperatur", "3.4 °C"), ("Wind", "14 km/h"), ("Regen heute", "2.1 mm"), ("PV-Leistung", "640 W"), ("Netzbezug", "312 W"),
             ("Hausverbrauch", "952 W"), ("Batterie Speicher", "47 %"), ("Strompreis", "0.31 €/kWh"), ("Gasverbrauch heute", "18.4 kWh"),
             ("Wasserverbrauch heute", "212 l"), ("Luftqualität Wohnzimmer CO2", "860 ppm"), ("Feinstaub draußen", "12 µg/m³")]:
    add("sensor", n, s, None)
add("weather", "Wetter Zuhause", "cloudy", None, [], {"temperature": "3.4 °C", "forecast": "morgen 5 °C, Regen am Nachmittag"})
add("vacuum", "Saugroboter Robbie", "docked", "Wohnzimmer", ["Robbie", "Staubsauger"], {"battery": "100%"})
add("person", "Alex", "home", None); add("person", "Sam", "not_home", None); add("person", "Lena", "home", None); add("person", "Tim", "Schule", None)
for n, s in [("Urlaubsmodus", "off"), ("Gäste da", "off"), ("Nachtmodus", "off"), ("Weihnachtsdeko Automatik", "on")]:
    add("input_boolean", n, s, None)
for n in ["Guten Morgen", "Gute Nacht", "Filmabend", "Abendessen", "Alles aus", "Lüften"]:
    add("scene", n, "scening", None)
add("todo", "Einkaufsliste", "5", None, ["Einkaufszettel"]); add("todo", "Aufgaben", "3", None)
add("timer", "Küchentimer", "idle", "Küche")
add("calendar", "Familienkalender", "off", None, [], {"next": "Mo 15:30 Zahnarzt Tim"})

head = """Du bist ein Sprachassistent für Home Assistant in einem Einfamilienhaus.
Beantworte Fragen über die Welt wahrheitsgemäß. Antworte auf Deutsch, in einfachem Text, kurz und auf den Punkt,
denn deine Antwort wird per Sprachausgabe vorgelesen: keine Aufzählungszeichen, keine Emojis, kein Markdown.
Wenn der Nutzer das Zuhause steuern will, verwende die bereitgestellten Werkzeuge und bestätige die Aktion in einem Satz.
Wenn der Nutzer nach dem Zustand eines Geräts fragt, antworte anhand der Daten unten; rate nicht.
Wenn ein Gerät nicht eindeutig ist, frage kurz nach dem Raum. Steuere niemals Schlösser oder das Garagentor ohne ausdrückliche Bestätigung.
Aktuelle Uhrzeit: 19:42. Heutiges Datum: Sonntag, 13. Dezember 2026.

Verfügbare Werkzeuge: HassTurnOn, HassTurnOff, HassLightSet (brightness, color), HassClimateSetTemperature,
HassSetPosition (position 0-100), HassMediaPause, HassMediaUnpause, HassMediaNext, HassSetVolume, HassStartTimer,
HassCancelTimer, HassListAddItem, HassVacuumStart, HassVacuumReturnToBase, GetLiveContext, GetDateTime.

Statische Übersicht der Bereiche und Geräte in diesem Zuhause:
"""
lines = []
for i, (dom, name, state, area, aliases, attrs) in enumerate(ents):
    lines.append(f"- names: {name}" + (", " + ", ".join(aliases) if aliases else ""))
    lines.append(f"  domain: {dom}")
    lines.append(f"  state: '{state}'")
    if area: lines.append(f"  areas: {area}")
    if attrs:
        lines.append("  attributes:")
        for k, v in attrs.items(): lines.append(f"    {k}: '{v}'")
text = head + "\n".join(lines) + "\n"
open(sys.argv[1], "w").write(text)
print(len(ents), "entities,", len(text), "chars")
