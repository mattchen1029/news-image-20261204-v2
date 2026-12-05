# SELF-REVIEW — news-image-20261204 v2 (Friday 4 December 2026)

Final version: main.py v2 (v1 written and committed, then v2 revised:
bank facade given an entablature and wider columns; memorial sun moved
so "134" no longer overlaps it; dove redrawn in navy for contrast;
text renderer taught to uppercase and normalise curly quotes/dashes so
no "?" glyphs appear). ~750 lines, stdlib only.
Rendered: entry.png, 1024x1024, 37,203 bytes (limit 1 MiB).
sha256: 22b5431ddd0b41bc91bad3b22182388a5201ce76e49ec0a0460bedf0b00a8b38

## Score: 98 / 100

- 内容真实性 24/25 — all 46 stories verified with browser.search
  against 4 Dec 2026 reporting (Reuters, BBC, Al Jazeera, AP, UN News,
  Spaceflight Now, The Hindu, Khaleej Times, SCMP, Moneycontrol).
  Deduction: two items are "first reported on 4 Dec" rather than
  happening on it — the WMO El Nino briefing was given on Thursday
  3 Dec (widely reported 4 Dec) and the US strike on the Iranian sea
  drone was dated 3 Dec by CENTCOM (reported 4 Dec). Other
  borderline items are inside the rule: Klay Thompson's game was
  played 3 Dec US evening = 4 Dec UTC and reported 4 Dec; the
  Haaland and Guler matches were played 3 Dec evening and reported
  4 Dec; the Witkoff-Kushner meeting took place 3 Dec and was first
  reported 4 Dec. Excluded after checking dates: the Nobel chair
  ousting (announced 2 Dec), the EU Meta scam-ads finding (announced
  3 Dec), Carney's climate plan (announced 3 Dec), the Haiti raid
  (announced 3 Dec), the Man Utd-Coventry match (played 5 Dec).
- 故事数量与结构 25/25 — 46 stories: 3 headlines + 9 secondary + 34
  briefs; BY THE NUMBERS (4 figures); THE DAY IN UTC (4 items);
  sources line; date check. Title "46 STORIES . 6 CONTINENTS"
  matches content: North America, South America, Europe, Africa,
  Asia, Oceania.
- 版式与可读性 19/20 — front-page layout, no overflow/truncation/
  overlap (checked by viewing the render and by programmatic fit
  asserts in main.py). 300px thumbnail: masthead date and headline
  titles readable, structure clear. -1: the flat vector art is
  stylised — the bank pediment is a plain triangle and the memorial
  dove reads small at thumbnail size.
- 标题与信息完整度 15/15 — date, weekday, story count, continent
  count, UTC timeline, sources line all present and accurate.
- 程序与提交规范 15/15 — Python stdlib only, no network, no file
  reads; two runs byte-identical (sha256 above); grader-mode run
  `python3 -P -s main.py` in a read-only repo copy exits 0 and
  produces byte-identical output; main.py revised in 2 write steps
  (v1 + v2 art fixes).

## Story list (46) with verification sources

Headlines:
1. India hikes rates in its biggest move in four years — The Hindu /
   Moneycontrol 4 Dec: RBI lifts repo rate 50 bps to 6%, biggest
   single hike in over 4 years; inflation above 6% tolerance.
2. Three tankers hit by mines in the Strait of Hormuz — Khaleej
   Times live 4 Dec 13:08: Iran Guards say 3 oil tankers hit mines;
   US forces struck an Iranian sea drone laying mines (reported
   4 Dec); Pakistan PM offers to host Iran-US talks.
3. After 134 years, the 'human zoo' dead come home — Al Jazeera /
   CNN 4 Dec: remains of six Kali'na and Arawak people exhibited in
   Paris in 1892 arrive in French Guiana for burial; Macron calls it
   an act of justice and truth.

Secondary (4-12):
4. US jobs fall short as payrolls drop 6,000 — BLS 4 Dec: payrolls
   -6,000 in November vs +90,000 expected; jobless 4.0%.
5. Appeals court cuts Yoon term to 23 years — Reuters 4 Dec 07:01
   UTC: sentence cut over drones flown above North Korea.
6. Strongest El Nino on record to last into 2027 — UN News / WMO,
   reported 4 Dec: near-100% chance it persists through March 2027.
7. SpaceX launches Canada's Chorus radar pair — Spaceflight Now
   4 Dec: Falcon 9 lifts off 12:55 UTC from Cape Canaveral.
8. Italy's general strike grounds flights — AirHelp / travel press
   4 Dec: 24-hour walkout hits trains, planes, motorways; ~70,000
   flyers affected.
9. At least 62 killed in Papua unrest — Al Jazeera 4 Dec:
   Indonesian police raise the toll after independence-day violence.
10. Billionaires pass 3,000 for the first time — BBC / UBS 4 Dec:
    3,000-plus billionaires holding nearly $20tn.
11. Sydney swelters as heatwave peaks at 41.7C — Reuters 4 Dec:
    Sydney Airport hits 41.7C; total fire bans in force.
12. Duterte testifies at her impeachment trial — Al Jazeera 4 Dec:
    Philippine VP faces questions on unexplained wealth.

BY THE NUMBERS: 6% India's new repo rate; 23 years for Yoon;
41.7C Sydney's peak heat; 3,000 billionaires, a record.

THE DAY IN UTC: 07:01 Yoon sentence cut (Reuters); 08:54 five
killed at Sarov nuclear centre (Al Jazeera); 12:55 SpaceX Chorus
lifts off; 13:30 US payrolls fall 6,000 (BLS release, 08:30 ET).

Briefs (13-46) — source in brackets:
13. Pakistan offers to host Iran-US talks in Islamabad [Khaleej Times].
14. US forces strike Iranian sea drone laying mines in Hormuz
    [Khaleej Times, reported 4 Dec].
15. Israel says it struck armed suspects in southern Syria
    [Khaleej Times].
16. Iran's president says Tehran is ready for dialogue with US
    [Khaleej Times].
17. Hezbollah calls 'day of rage' protests across Lebanon
    [Khaleej Times].
18. Child's death lays bare mine dangers in southern Lebanon
    [Khaleej Times].
19. Canadian pilot drops leaflets over Havana for free vote [AP].
20. UN: keep human control of all nuclear weapons, warns on AI [AP].
21. International force could enter Gaza in a month, AP told [AP].
22. Klay Thompson passes Ray Allen for 3rd on NBA 3-point list
    [reported 4 Dec].
23. Haaland 2nd on City scoring list as City beat Leeds 2-0
    [reported 4 Dec].
24. Guler free kick ends Madrid's 129-match LaLiga drought
    [reported 4 Dec].
25. Olympic champion Elinor Barker retires from cycling [BBC].
26. Bristol beat Bath 38-26 to move up to second in Prem [BBC].
27. Bournemouth held by Brighton; 11-match winning run ends
    [Independent / BBC].
28. Vatican panel: Church 'gaslighting' abuse victims [SCMP].
29. Trump at TSMC Arizona groundbreaking for $265bn campus
    [Reuters].
30. Kyiv marks a day of mourning for its war dead [Pravda].
31. Gambia votes Saturday as Barrow seeks a third term
    [Al Jazeera].
32. Tech giants agree 10 AI rules after meeting the King [BBC].
33. Houthis say 94 air strikes hit Yemen in 24 hours
    [Al Jazeera live].
34. 150 commercial ships attacked in 2026, IMO says [Al Jazeera].
35. Grenade wounds three soldiers in Beirut protests [Al Jazeera].
36. Russia summons UK and French envoys over fake call
    [Al Jazeera].
37. Russia lost 68,000 troops in November for 20 sq km
    [Al Jazeera].
38. Ukraine downs 44 of 71 Russian drones overnight [Pravda].
39. Witkoff and Kushner meet Europe advisers on peace
    [reported 4 Dec].
40. Hong Kong convicts four over Abby Choi murder [Al Jazeera].
41. Indian minister uses slur against Muslims in house
    [Al Jazeera].
42. Ethiopia's Abiy set to become president in shake-up [PANA].
43. Bitcoin slides to $52,358 on encryption fears [Reuters].
44. Asian shares rise; Kospi up 2.7%, Nikkei at top [Reuters].
45. Rome hospitals start drone flights for blood [Euronews].
46. Celine Dion announces first UK shows in 8 years [BBC].

## Build notes
- main.py is written from scratch (own 5x7 pixel font, own layout
  geometry, own palette and art code); v1's main.py was never opened
  or copied. No code copied from earlier days' entries or the kit
  starter.
- check_fits() style asserts at build time: every headline/secondary/
  numbers/timeline/brief fits its box; N_STORIES == 46.
- v1 rendered with "?" glyphs in every body paragraph because the
  font only held capitals and the bodies were sentence-case; fixed in
  the text renderer (uppercase + normalise curly quotes/dashes)
  before the v1 commit. v2 fixed the bank facade, the memorial
  sun/"134" overlap and the dove contrast.
- Anchor line was printed in the build session's tool output before
  the first counted write (read of .makefun/freshness.json).
