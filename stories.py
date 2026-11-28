# -*- coding: utf-8 -*-
"""Story data for the Friday 27 November 2026 front page.

Written from the independently verified facts: 28 stories carried over
from the round-1 verification (wrong-date items removed), plus four
replacements first reported on 27 Nov 2026 (New Zealand final count,
Niger soldiers killed, Russian flotilla turns back, Puig-Artessence deal).

Each item records what happened, the first-reported UTC time on 27 Nov
2026, its source and its credibility level.
Levels: CONFIRMED (two or more outlets), OFFICIAL (on the record),
REPORTED (one wire or outlet), CLAIM (one side's account).
Region codes drive the colour bar and the map dots.
"""

# Big headline cards, in reading order.
BIG = [
    dict(
        id=1, region="ME", level="CONFIRMED",
        kicker="MIDDLE EAST \u00b7 WAR & OIL",
        headline="HORMUZ SHUT, OIL AT $95.44",
        text="US disables the Pacific Archer; Iran keeps the strait shut. "
             "Brent $95.44.",
        stat="15TH SHIP SINCE APRIL \u00b7 $95.44",
        source="Reuters \u00b7 CENTCOM \u00b7 AP",
        scene="tanker", utc="12:56", lon=56.3, lat=26.5,
    ),
    dict(
        id=2, region="EU", level="CONFIRMED",
        kicker="BRITAIN \u00b7 CYBER",
        headline="8.4M HIT BY DWP CYBER SHUTDOWN",
        text="DWP pulls online services after a cyber incident; 8.4m hit. "
             "Payments continue.",
        stat="8.4m CLAIMANTS AFFECTED",
        source="BBC \u00b7 DWP \u00b7 Xinhua",
        scene="laptop", utc="13:55", lon=-0.1, lat=51.5,
    ),
    dict(
        id=3, region="AF", level="CONFIRMED",
        kicker="KENYA \u00b7 LAW",
        headline="123 DEATHS: CONVICTED",
        text="Mackenzie convicted over 123 deaths at Shakahola; already "
             "serving 200 years.",
        stat="ALREADY SERVING 200 YEARS",
        source="Reuters \u00b7 AP \u00b7 Al Jazeera",
        scene="scales", utc="15:36", lon=39.5, lat=-3.0,
    ),
]

# Second-tier cards, five across and two down.
SMALL = [
    dict(
        id=4, region="ME", level="OFFICIAL",
        stat="2008-25", headline="IRAQ: $100bn LOST TO SMUGGLING",
        text="Baghdad estimates $100bn lost in Kurdistan; Trump backs PM",
        source="Reuters", lon=44.4, lat=33.3,
    ),
    dict(
        id=5, region="NA", level="CONFIRMED",
        stat="QUEBEC", headline="CANADA UPHOLDS BILL 21",
        text="Court keeps Quebec law, except for legislators",
        source="AP \u00b7 SCC \u00b7 CBC", lon=-75.7, lat=45.4,
    ),
    dict(
        id=6, region="EU", level="CONFIRMED",
        stat="10 DAYS", headline="14 DIE OFF EL HIERRO",
        text="Boat 10 days from Gambia; 14 dead",
        source="Reuters \u00b7 Xinhua", lon=-18.0, lat=27.7,
    ),
    dict(
        id=7, region="AF", level="CONFIRMED",
        stat="MAQANZA", headline="14,000 FLEE BLUE NILE",
        text="Army retakes Maqanza; 14,000 flee south",
        source="Anadolu \u00b7 SUNA", lon=33.9, lat=11.0,
    ),
    dict(
        id=8, region="ME", level="CONFIRMED",
        stat="JABALIA", headline="7 KILLED ACROSS GAZA",
        text="Strikes hit north Gaza, Gaza City and Rafah",
        source="Anadolu \u00b7 WAFA", lon=34.5, lat=31.5,
    ),
    dict(
        id=9, region="RU", level="OFFICIAL",
        stat="TO 31 MAR", headline="RUSSIA EXTENDS JET FUEL BAN",
        text="Ban runs to 31 March 2027",
        source="Govt of Russia", lon=37.6, lat=55.7,
    ),
    dict(
        id=10, region="NA", level="REPORTED",
        stat="HACKED", headline="AIR FORCE CLOUD BREACHED",
        text="Hackers reach Cloud One control plane",
        source="Reuters", lon=-77.0, lat=38.9,
    ),
    dict(
        id=11, region="LA", level="CONFIRMED",
        stat="CASA CIVIL", headline="LULA PICKS CAMILO SANTANA",
        text="Senator to run Casa Civil from January",
        source="Folha \u00b7 Band", lon=-47.9, lat=-15.8,
    ),
    dict(
        id=12, region="OC", level="CONFIRMED",
        stat="65 OF 130", headline="NZ VOTE ENDS IN DEADLOCK",
        text="Coalition one seat short; Opportunity holds 7",
        source="AP \u00b7 Reuters \u00b7 Xinhua", utc="05:04",
        lon=174.8, lat=-41.3,
    ),
    dict(
        id=13, region="AF", level="REPORTED",
        stat="20 INJURED", headline="13 SOLDIERS KILLED IN NIGER",
        text="Militants hit National Guard post in south-west",
        source="Reuters", utc="11:49", lon=2.1, lat=13.5,
    ),
]

# One-line briefs, two columns at the foot of the page.
BRIEFS = [
    dict(region="ME", level="OFFICIAL",
         text="UN chief condemns Thursday\u2019s Kuwait drone attack", src="UN"),
    dict(region="RU", level="OFFICIAL",
         text="Putin commissions Perm sub", src="Kremlin"),
    dict(region="RU", level="REPORTED",
         text="Zelensky admits Libya raid uncoordinated", src="AFP"),
    dict(region="EU", level="REPORTED",
         text="Italy: Kyiv gave no Libya notice", src="ANSA"),
    dict(region="EU", level="REPORTED",
         text="Serbia winners pick Sai\u010di\u0107 for president", src="AP"),
    dict(region="AS", level="REPORTED",
         text="Japan house rejects censure of minister", src="CCTV"),
    dict(region="AS", level="OFFICIAL",
         text="Jakarta answers US AI-chip rule", src="Antara"),
    dict(region="EU", level="OFFICIAL",
         text="ECB: one-year inflation expectations hit 3.5%", src="ECB"),
    dict(region="EU", level="OFFICIAL",
         text="EU ombudswoman presses AI standards", src="EU"),
    dict(region="EU", level="CONFIRMED",
         text="Norse Atlantic\u2019s Norway unit bankrupt", src="AP \u00b7 Reuters"),
    dict(region="EU", level="OFFICIAL",
         text="UEFA probes Besiktas, Marseille violence", src="UEFA"),
    dict(region="ME", level="CLAIM",
         text="Yemen: 104 Saudi strikes in 24 hours", src="Houthis"),
    dict(region="LA", level="REPORTED",
         text="Ecuador enters silence before vote", src="Prensa Latina"),
    dict(region="AS", level="REPORTED",
         text="Vietnam launches APEC 2027 host year", src="VNA"),
    dict(region="OC", level="OFFICIAL",
         text="Rocket Lab orbits StriX-13 from Mahia", src="Rocket Lab"),
    dict(region="EU", level="REPORTED",
         text="UK moves to curb SLAPP suits", src="BBC"),
    dict(region="ME", level="CLAIM",
         text="Iran says navy retook two tankers from US", src="IRNA"),
    dict(region="RU", level="REPORTED",
         text="Russian flotilla turns back after warship sunk", src="Reuters"),
    dict(region="EU", level="REPORTED",
         text="Puig buys 75% of Artessence in $1.9bn deal", src="Reuters"),
]

# Region colour bars. Shares are computed from the lists above at render
# time; the order here is the display order.
REGIONS = [
    ("MIDDLE EAST", "ME", "#8C1C16"),
    ("EUROPE", "EU", "#12233A"),
    ("RUSSIA", "RU", "#2E4A66"),
    ("AFRICA", "AF", "#C0271F"),
    ("N. AMERICA", "NA", "#46647F"),
    ("LATIN AMERICA", "LA", "#7A6A55"),
    ("ASIA", "AS", "#5F7C95"),
    ("OCEANIA", "OC", "#B9A88F"),
]

# Six big numbers across the top of the page.
KPI = [
    ("$95.44", "Brent settles; first weekly gain in November"),
    ("8.4m", "UK claimants locked out of DWP online services"),
    ("123", "Shakahola cult deaths; Mackenzie convicted"),
    ("$100bn", "Iraq\u2019s oil-smuggling losses, 2008-25"),
    ("14", "migrants dead off El Hierro"),
    ("7", "Palestinians killed in Friday\u2019s Gaza strikes"),
]

# UTC timeline nodes, in time order.
TIMELINE = [
    ("00:15", "Rocket Lab", "launch, NZ"),
    ("05:04", "NZ count out", "65 of 130"),
    ("11:49", "Niger toll", "13 soldiers"),
    ("12:56", "US disables", "tanker, Gulf"),
    ("13:55", "DWP cyber", "statement, UK"),
    ("15:36", "Mackenzie", "convicted"),
    ("17:38", "Houthis claim", "104 Saudi strikes"),
    ("19:22", "Puig buys", "Artessence"),
]

# Excluded items: dated, so the reader sees nothing from another day
# slipped in. Two of these are the round-1 stories removed for wrong dates.
DATE_CHECK = [
    ("MON 23", "Andy Taylor, Duran Duran guitarist, dies at 65"),
    ("WED 25", "Sudan rejects Ethiopia as talks venue"),
    ("THU 26", "Thanksgiving storm: 800,000+ without power"),
    ("THU 26", "Kuwait drone attack kills 2 Italian technicians"),
    ("THU 26", "Saudi coalition says 50 Houthi targets hit"),
    ("THU 26", "FIFA and AFP confirm cyberattacks"),
    ("THU 26", "Pashinyan: Russian border guards to leave Armenia"),
    ("THU 26", "Putin signs Arctic strategy to 2035"),
    ("SUN 29", "Spain and Ecuador hold elections"),
    ("MON 30", "Bolivia strike; India GDP data"),
]
