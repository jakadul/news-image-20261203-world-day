"""What the page says: every story of Thursday 3 December 2026, with its number and its source.

Badges: CONFIRMED (two or more outlets), REPORTED (one outlet), OFFICIAL (the authority's own word),
CLAIM (one side, unverified), TODAY (scheduled for 3 Dec), FORECAST (timed event later today).
"""

DATE = "Thursday 3 December 2026"

# One line under the date: the day at a glance.
DEK = ("Ukraine counts 25 dead · Kim leaves China · 224 feared dead off Mauritania · "
       "November past 2°C · Clipper passes Earth tonight")

NUMBERS = [
    ("25", "killed across Ukraine, Wed"),
    ("224", "feared dead off Mauritania"),
    ("2°C+", "November above pre-industrial"),
    ("20:14 UTC", "Europa Clipper passes Earth"),
    ("19 mn", "acutely hungry in Sudan"),
    ("−208", "Dow futures, points"),
]

# Panels: (scene, corner number, region · topic, headline, one line, source, badge, map lon, map lat)
LEAD = [
    ("war", "25 KILLED", "UKRAINE · WAR",
     "Ukraine counts 25 dead from Wednesday's strikes",
     "German embassy and National Opera hit in Kyiv; 90+ hurt. Thursday: an Obolon mall strike kills 4 more.",
     "BBC · REUTERS", "CONFIRMED", 30.5, 50.4,
     "Strikes now hit embassies; NATO warns the war could spread."),
    ("train", "VISIT ENDS", "CHINA · NORTH KOREA",
     "Kim Jong Un ends China state visit, heads home",
     "Seoul's spy agency expected him back Thursday after talks with Xi; his first trip billed a 'state visit'.",
     "YONHAP · NIS", "REPORTED", 116.4, 39.9,
     "Closer Beijing–Pyongyang ties before the G20 in Miami."),
    ("climate", "+2°C", "GLOBAL · CLIMATE",
     "November is first month past 2°C of warming",
     "AFP analysis of Copernicus data; daily record of 2.24°C above 1850–1900 on 23 November.",
     "AFP · COPERNICUS", "REPORTED", None, None,
     "A month, not the long-term average Paris counts."),
]

PANELS = [
    ("boat", "224 FEARED", "AFRICA · MIGRATION",
     "Up to 224 feared dead off Mauritania",
     "~395 left Senegal for the Canaries; 171 survived. Toll disputed.",
     "BBC", "REPORTED", -17.0, 20.9),
    ("riyadh", "4 INJURED", "SAUDI ARABIA",
     "Houthi missile debris hits Riyadh tower",
     "Intercepted over the capital; an office block is hit.",
     "ARAB NEWS · SPA", "CONFIRMED", 46.7, 24.7),
    ("chip", "10:00 ET", "UNITED STATES · TECH",
     "Nvidia's Huang faces Senate on chips",
     "Banking Committee asks if AI chips slipped past export curbs.",
     "AL JAZEERA", "TODAY", -77.0, 38.9),
    ("blockade", "85.8% INFLATION", "IRAN · ENERGY",
     "Iran vows to break the US naval blockade",
     "Dollar at 305,200 tomans; 33 Hormuz ship strikes in Nov.",
     "TOI · GUARDIAN", "REPORTED", 56.3, 26.6),
    ("church", "LEO XIV", "VATICAN · WEST BANK",
     "Pope condemns West Bank church attacks",
     "Calls Taybeh church arson 'racist and anti-Christian'.",
     "AP", "CONFIRMED", 35.3, 31.9),
    ("haiti", "TROOPS IN", "HAITI · SECURITY",
     "Salvadoran troops move on Haiti's gangs",
     "Push to retake gang-held ground near Port-au-Prince.",
     "FRANCE 24", "REPORTED", -72.3, 18.6),
    ("space", "20:14 UTC", "SPACE · SCIENCE",
     "Europa Clipper skims past Earth tonight",
     "~3,200 km over the Atlantic, west of Africa; slingshot to Jupiter.",
     "NASA JPL", "FORECAST", -20.0, 10.0),
    ("famine", "$2.8BN GAP", "AFRICA · HUNGER",
     "UN warns famine risk is rising in Africa",
     "Sudan: 19 million acutely hungry; Somalia: 1.5 million.",
     "UN · AL JAZEERA", "OFFICIAL", 32.5, 15.6),
    ("jets", "AIR PATROLS", "EAST ASIA · SECURITY",
     "Japan rejects China's East China Sea claims",
     "Beijing sets combat-ready air patrols near the Senkakus.",
     "SCMP · BLOOMBERG", "REPORTED", 123.5, 25.8),
    ("market", "DOW −208", "MARKETS",
     "Wall Street futures slip as AI stocks sold",
     "Ends a 7-day Dow run; Salesforce −10% after hours.",
     "INVESTOPEDIA", "REPORTED", -74.0, 40.7),
]

ALSO = [
    ("KYIV", "Mall strike in Obolon kills 4", "REUTERS"),
    ("KHARKIV", "6 killed at a bus station", "BBC"),
    ("US SENATE", "Epstein files bill passes unanimously", "ONETURN"),
    ("YEMEN", "Houthis claim 124 Saudi strikes", "CLAIM"),
    ("US", "NSA: AI finds threaten encryption", "K. HERALD"),
    ("CAMBODIA", "3 ships with N. Korean cargo seized", "US DOC"),
    ("CLIMATE", "WMO: El Niño to last through March", "UN"),
    ("UN", "UAE candidate puts Sudan first in SG race", "AJ"),
    ("ITALY", "Salvini: 'Islamic hatred' top problem", "AJ"),
    ("ETHIOPIA", "Abiy's Eritrea remark draws fire", "ADDIS"),
    ("HORN", "'97 killed' strike claim unverified", "FACT-CHECK"),
    ("MEXICO", "Baja California floods: evacuations", "WIRES"),
    ("BANGLADESH", "ADB lends $350m for schools", "ADB"),
    ("NVIDIA", "Shares −2.4% premarket, $148.12", "FINNHUB"),
    ("US DATA", "Jobless claims 08:30, ISM 10:00 ET", "TODAY"),
    ("NEPAL", "Plan to declare 3,915 missing dead", "ANNAPURNA"),
]

NOT_TODAY = (
    "Kim Keon Hee term upheld 19 Nov · Fort Hood execution stayed 1 Dec · "
    "UAE left Sudan Quad 2 Dec · PNG Bougainville vote 2 Dec"
)
