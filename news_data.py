"""Verified world news dataset for Sunday, 6 December 2026 (04:15 UTC edition).

40 stories across 11 regions, with explicit event dates, reputable sources,
and [REFRESH] markers on developing 6 Dec UTC events.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Story:
    region: str
    date_tag: str
    headline: str
    summary: str
    source: str
    refresh: bool = False


LEAD_STORIES: list[dict] = [
    {
        "id": "L1",
        "region": "MIDDLE EAST & GULF",
        "date_tag": "4-6 DEC",
        "refresh": True,
        "headline": "Hormuz Tankers Ablaze; US F-16 Down Near Oman",
        "bullets": [
            "IRGC reports 5 tankers hit by explosions/fire in Strait of Hormuz amid US-Iran friction (5-6 Dec) [ToI / Al Jazeera]",
            "US F-16 crashes off Oman (4 Dec); pilot ejects, rescued by unmanned drone boat; cause probed [Guardian / CBS]",
        ],
    },
    {
        "id": "L2",
        "region": "GLOBAL DIPLOMACY",
        "date_tag": "5-6 DEC",
        "refresh": True,
        "headline": "24th Doha Forum Opens Amid US-Iran & Gaza Impasse",
        "bullets": [
            "~6,750 delegates from 126 nations meet; UN chief Guterres slams UNSC paralysis & Gaza toll (5-6 Dec) [UN / Arab News]",
            "Iran FM Araghchi sets 7 terms for US talks; MI6 chief warns of AI & cognitive threats [MEE / Guardian]",
        ],
    },
    {
        "id": "L3",
        "region": "SOUTH ASIA",
        "date_tag": "4-5 DEC",
        "refresh": False,
        "headline": "Balochistan Reko Diq Mine Siege Kills 8 Hostages",
        "bullets": [
            "BLF militants raid Barrick copper-gold camp (4-5 Dec); 8 hostages (1 Australian, 2 S. African, 5 Pakistani) & 1 soldier die [The Hindu / Al Jazeera]",
            "Security forces neutralize attackers; Australia PM Albanese condemns attack [Guardian]",
        ],
    },
]

# 37 supporting stories across 11 regions (3 leads + 37 = 40 total stories)
SECTIONS: dict[str, list[Story]] = {
    "MIDDLE EAST & GULF": [
        Story(
            "Middle East & Gulf",
            "5 DEC",
            "Gaza: Winter Storms Flood 12 Camps",
            "Heavy rain inundates 12 displacement camps, hitting >1,000 families (~4,000 people).",
            "News.cn / Save the Children",
        ),
        Story(
            "Middle East & Gulf",
            "5-6 DEC",
            "Lebanon: Beirut Clashes Enter Day 5",
            "Hezbollah supporters clash with army over referral of explosives case to judiciary.",
            "Al Jazeera / The Hindu",
            refresh=True,
        ),
        Story(
            "Middle East & Gulf",
            "6 DEC",
            "Israel: Coalition Deadline Looms Today",
            "Yashar's Gadi Eisenkot faces Dec 6 deadline in UTJ talks to unseat PM Netanyahu.",
            "Al Jazeera / BSS",
            refresh=True,
        ),
        Story(
            "Middle East & Gulf",
            "5 DEC",
            "Yemen: UN Warns on Aid Funding Gap",
            "UN agencies warn budget shortfalls threaten lifesaving services for millions.",
            "UN / OCHA",
        ),
    ],
    "SOUTH ASIA": [
        Story(
            "South Asia",
            "5 DEC",
            "India: Quota Debate & Delhi Smog Curbs",
            "Parliament debates Lok Sabha expansion & 33% women's quota amid toxic air controls.",
            "TBS / Wikipedia",
        ),
        Story(
            "South Asia",
            "5 DEC",
            "Bangladesh: Dhaka Garment Wage Protests",
            "Ready-made garment workers clash with police in Mirpur over low pay & living costs.",
            "Wikipedia / TBS",
        ),
    ],
    "SUB-SAHARAN AFRICA": [
        Story(
            "Sub-Saharan Africa",
            "5-6 DEC",
            "DR Congo: Fighting Near Uvira Displaces",
            "FARDC clashes with Kabila-led FRN rebels near Uvira drive refugees into Burundi.",
            "Al Jazeera / AA",
            refresh=True,
        ),
        Story(
            "Sub-Saharan Africa",
            "5 DEC",
            "Nigeria: Plateau Raids Kill Over 30",
            "Armed attacks in Barkin Ladi kill 30+ (up to 50-60 reported) & displace thousands.",
            "Al Jazeera / ThisDay",
        ),
        Story(
            "Sub-Saharan Africa",
            "5 DEC",
            "Sudan Quad Exit; Namibia WHO Milestone",
            "UAE exits Sudan peace Quad; WHO clears Namibia of trachoma; SA water costs ~3% GDP.",
            "PeaceNews / WHO / WB",
        ),
    ],
    "EAST ASIA": [
        Story(
            "East Asia",
            "4-5 DEC",
            "China: Fujian Tunnel Blaze Kills 26",
            "Truck fire in Fuding's Jikeng Tunnel kills 26 (22 at scene, 4 in hospital); MAC reacts.",
            "AA / Focus Taiwan",
        ),
        Story(
            "East Asia",
            "4-5 DEC",
            "China-Japan: PLA Air & Intel Patrols",
            "PLA Eastern Theater flies bombers & intel jets near Japan's southwest islands.",
            "ISW",
        ),
        Story(
            "East Asia",
            "4-5 DEC",
            "S. Korea: AI Chips Push Exports >$1T",
            "Nov shipments hit record $121B on AI demand, lifting 2026 exports past $1 trillion.",
            "Serrari / Bus. Std.",
        ),
        Story(
            "East Asia",
            "5 DEC",
            "US Panel: Subsea Cables & Space Risk",
            "Congressional report warns of China ASAT test & urges Taiwan-Japan-ROK cable repair.",
            "MK / AP",
        ),
    ],
    "SOUTHEAST ASIA": [
        Story(
            "Southeast Asia",
            "5 DEC",
            "Philippines: Duterte Vote Set Dec 17",
            "Senate impeachment court sets tentative Dec 17 vote; Manila ratifies ASEAN extradition.",
            "Manila Times / Bernama",
        ),
        Story(
            "Southeast Asia",
            "4-5 DEC",
            "Malaysia-Singapore: Ipoh Leaders Summit",
            "PM Anwar & PM Wong meet in Ipoh for 13th retreat, advancing maritime border talks.",
            "The Star / Zaobao",
        ),
        Story(
            "Southeast Asia",
            "5-6 DEC",
            "Indonesia: Mt. Dukono 800m Ash Plume",
            "North Maluku volcano stays on Level II Alert with 4km exclusion zone around crater.",
            "ANTARA",
        ),
        Story(
            "Southeast Asia",
            "5 DEC",
            "Indonesia: 20 Yrs Since Pangandaran",
            "UNESCO & BMKG wrap up Tsunami Ready drills marking 20 years after 2006 quake.",
            "UNESCO / BMKG",
        ),
    ],
    "WESTERN & CENTRAL EUROPE": [
        Story(
            "Western Europe",
            "5-6 DEC",
            "UK-France: Moscow Call 'Crude Forgery'",
            "London & Paris reject leaked Macron-Burnham Ukraine 'transcript' after Moscow summons.",
            "Guardian / Taipei Times",
        ),
        Story(
            "Western Europe",
            "5-6 DEC",
            "France: Halves Russian Visas by 2027",
            "FM Barrot in Narva pledges 50% visa cut & tighter Schengen diplomat checks.",
            "Al Jazeera / TVP World",
        ),
        Story(
            "Western Europe",
            "NOV/5 DEC",
            "Spain: PP-Vox Shift Unseats Sanchez",
            "Fallout widens after conservative-far right majority wins lower house in election.",
            "TBS",
        ),
        Story(
            "Western Europe",
            "5 DEC",
            "Poland: President Vetoes Abortion Bills",
            "Pres. Karol Nawrocki vetoes bills easing abortion & fetal abnormality rules.",
            "Wikipedia",
        ),
    ],
    "EASTERN EUROPE & RUSSIA": [
        Story(
            "Eastern Europe",
            "5-6 DEC",
            "Tver: Ukraine Hits Redkino Fuel Plant",
            "Drones & missiles strike sanctioned plant making Kh-55/Kh-101 missile fuel additives.",
            "Kyiv Ind. / RBC-UA",
        ),
        Story(
            "Eastern Europe",
            "5 DEC",
            "Ukraine: Kaniv Hydro Hit; MI6 Tally",
            "Russian strikes hit Kaniv dam & grid; MI6 estimates >1.6M Russian casualties.",
            "ISW / Guardian",
        ),
        Story(
            "Eastern Europe",
            "5 DEC",
            "Moscow: Gorky Park 95th Ice Season",
            "Gorky Park opens milestone 95th winter skating season with masquerade.",
            "Global Times / News.cn",
        ),
    ],
    "OCEANIA & PACIFIC": [
        Story(
            "Oceania",
            "4-5 DEC",
            "Fiji M6.4 Quake; NZ Cuts ETS 18%",
            "Deep 575km M6.4 quake hits Fiji (no tsunami); NZ cuts power ETS factor 18% on renewables.",
            "MetroTV / Carbon Pulse",
        ),
    ],
    "NORTH AMERICA": [
        Story(
            "North America",
            "5 DEC",
            "Texas: Nidal Hasan Executed by Squad",
            "Ex-Army Maj. executed at Fort Hood for 2009 shooting; first US military execution since 1961.",
            "US Army / TPR",
        ),
        Story(
            "North America",
            "4 DEC",
            "Maryland: Ex-NSA Bolton Gets 6 Months",
            "John Bolton sentenced to 6 months prison & $2.25M fine over classified diaries.",
            "US DOJ / Forbes",
        ),
        Story(
            "North America",
            "6 DEC",
            "US Markets: 23/5 Trading Starts Tonight",
            "Nasdaq & NYSE Arca launch 23-hour weekday equity trading Sunday 21:00 ET.",
            "Sidley / Morgan Lewis",
            refresh=True,
        ),
        Story(
            "North America",
            "6 DEC",
            "US Weather: South Floods & CA Storms",
            "NWS issues Flood Watch for TN/VA/NC as heavy rains & atmospheric rivers hit US.",
            "TEMA / Guardian",
            refresh=True,
        ),
        Story(
            "North America",
            "5 DEC",
            "Canada: Carney Drops 2030 Climate Goal",
            "PM Mark Carney pivots policy toward fast-tracking energy & infrastructure projects.",
            "Al Jazeera / Guardian",
        ),
    ],
    "LATIN AMERICA & CARIBBEAN": [
        Story(
            "Latin America",
            "5 DEC",
            "Brazil: Pres. Lula Has Minor Surgery",
            "Lula, 81, undergoes skin-lesion & eyelid procedure in Sao Paulo; set to resume work.",
            "Zaobao",
        ),
        Story(
            "Latin America",
            "5 DEC",
            "Argentina: Mercosur Push & PECOM Fire",
            "Pres. Milei seeks bilateral trade freedom; Chubut probes PECOM plant leak.",
            "BA Times / ChemAnalyst",
        ),
        Story(
            "Latin America",
            "5 DEC",
            "Mexico: VinFast Buys COMPAS EV Plant",
            "Vietnam's VinFast agrees $370M buyout of Aguascalientes factory, its 1st in Americas.",
            "IntelliNews",
        ),
        Story(
            "Latin America",
            "3-5 DEC",
            "Venezuela Return & Colombia Arrests",
            "Edmundo Gonzalez returns from Spain exile (3 Dec); Cali police arrest 3 over bombings.",
            "Guardian / Al Jazeera",
        ),
    ],
}

BOTTOM_GLOBAL: list[Story] = [
    Story(
        "Global Climate",
        "5 DEC",
        "WMO: Record 'Super El Nino' Into Mar 2027",
        "Strongest El Nino since 1950 to peak Dec-Jan, raising global flood & drought risks.",
        "WMO",
    ),
    Story(
        "Spaceflight",
        "4-5 DEC",
        "SpaceX NROL-132; New Glenn Hot-Fire",
        "Falcon 9 orbits NRO sats (5 Dec, 21st booster landing); Blue Origin tests stage 2 (4 Dec).",
        "Spaceflight Now / Space.com",
    ),
    Story(
        "Global Sport",
        "6 DEC",
        "F1 Abu Dhabi Finale; CFP; Man Utd 3-1",
        "F1 finale runs today (Hadjar pole 5 Dec); CFP 12-team bracket today; Utd beat Coventry 3-1.",
        "Arab News / SportsBank",
        refresh=True,
    ),
]
