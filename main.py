#!/usr/bin/env python3
"""The Day in World News: Friday 4 December 2026.

One-file front page, Python standard library only, no network, no file
reads, deterministic: two runs write byte-identical entry.png.
Draws a 1024x1024 newspaper front page with 46 verified stories.
"""
import os
import struct
import zlib

W, H = 1024, 1024
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")

# ---------------------------------------------------------------- palette
INK = (18, 18, 18)
PAPER = (250, 247, 238)
NAVY = (20, 33, 61)
NAVY2 = (31, 48, 84)
RED = (178, 34, 34)
GOLD = (198, 148, 42)
TEAL = (14, 110, 110)
GREY = (110, 110, 105)
LIGHT = (232, 228, 216)
RULE = (150, 145, 130)
BLUE = (36, 84, 160)
GREEN = (34, 110, 60)
SKY = (176, 208, 232)
SAND = (226, 205, 160)

# ---------------------------------------------------------------- 5x7 font
# Glyphs written by hand for this entry: 7 rows of 5 pixels each.
F = {}


def _g(ch, rows):
    F[ch] = rows


_g("A", ["01110", "10001", "10001", "11111", "10001", "10001", "10001"])
_g("B", ["11110", "10001", "10001", "11110", "10001", "10001", "11110"])
_g("C", ["01110", "10001", "10000", "10000", "10000", "10001", "01110"])
_g("D", ["11110", "10001", "10001", "10001", "10001", "10001", "11110"])
_g("E", ["11111", "10000", "10000", "11110", "10000", "10000", "11111"])
_g("F", ["11111", "10000", "10000", "11110", "10000", "10000", "10000"])
_g("G", ["01110", "10001", "10000", "10111", "10001", "10001", "01111"])
_g("H", ["10001", "10001", "10001", "11111", "10001", "10001", "10001"])
_g("I", ["01110", "00100", "00100", "00100", "00100", "00100", "01110"])
_g("J", ["00111", "00010", "00010", "00010", "00010", "10010", "01100"])
_g("K", ["10001", "10010", "10100", "11000", "10100", "10010", "10001"])
_g("L", ["10000", "10000", "10000", "10000", "10000", "10000", "11111"])
_g("M", ["10001", "11011", "10101", "10101", "10001", "10001", "10001"])
_g("N", ["10001", "11001", "10101", "10011", "10001", "10001", "10001"])
_g("O", ["01110", "10001", "10001", "10001", "10001", "10001", "01110"])
_g("P", ["11110", "10001", "10001", "11110", "10000", "10000", "10000"])
_g("Q", ["01110", "10001", "10001", "10001", "10101", "10010", "01101"])
_g("R", ["11110", "10001", "10001", "11110", "10100", "10010", "10001"])
_g("S", ["01111", "10000", "10000", "01110", "00001", "00001", "11110"])
_g("T", ["11111", "00100", "00100", "00100", "00100", "00100", "00100"])
_g("U", ["10001", "10001", "10001", "10001", "10001", "10001", "01110"])
_g("V", ["10001", "10001", "10001", "10001", "10001", "01010", "00100"])
_g("W", ["10001", "10001", "10001", "10101", "10101", "11011", "10001"])
_g("X", ["10001", "10001", "01010", "00100", "01010", "10001", "10001"])
_g("Y", ["10001", "10001", "01010", "00100", "00100", "00100", "00100"])
_g("Z", ["11111", "00001", "00010", "00100", "01000", "10000", "11111"])
_g("0", ["01110", "10001", "10011", "10101", "11001", "10001", "01110"])
_g("1", ["00100", "01100", "00100", "00100", "00100", "00100", "01110"])
_g("2", ["01110", "10001", "00001", "00110", "01000", "10000", "11111"])
_g("3", ["11111", "00010", "00100", "00010", "00001", "10001", "01110"])
_g("4", ["00010", "00110", "01010", "10010", "11111", "00010", "00010"])
_g("5", ["11111", "10000", "11110", "00001", "00001", "10001", "01110"])
_g("6", ["00110", "01000", "10000", "11110", "10001", "10001", "01110"])
_g("7", ["11111", "00001", "00010", "00100", "01000", "01000", "01000"])
_g("8", ["01110", "10001", "10001", "01110", "10001", "10001", "01110"])
_g("9", ["01110", "10001", "10001", "01111", "00001", "00010", "01100"])
_g(" ", ["00000", "00000", "00000", "00000", "00000", "00000", "00000"])
_g(".", ["00000", "00000", "00000", "00000", "00000", "01100", "01100"])
_g(",", ["00000", "00000", "00000", "00000", "01100", "00100", "01000"])
_g(":", ["00000", "01100", "01100", "00000", "01100", "01100", "00000"])
_g(";", ["00000", "01100", "01100", "00000", "01100", "00100", "01000"])
_g("!", ["00100", "00100", "00100", "00100", "00100", "00000", "00100"])
_g("?", ["01110", "10001", "00001", "00110", "00100", "00000", "00100"])
_g("'", ["00100", "00100", "01000", "00000", "00000", "00000", "00000"])
_g('"', ["01010", "01010", "00000", "00000", "00000", "00000", "00000"])
_g("-", ["00000", "00000", "00000", "01110", "00000", "00000", "00000"])
_g("(", ["00010", "00100", "01000", "01000", "01000", "00100", "00010"])
_g(")", ["01000", "00100", "00010", "00010", "00010", "00100", "01000"])
_g("/", ["00001", "00010", "00010", "00100", "01000", "01000", "10000"])
_g("%", ["11001", "11010", "00010", "00100", "01000", "01011", "10011"])
_g("+", ["00000", "00100", "00100", "01110", "00100", "00100", "00000"])
_g("=", ["00000", "00000", "11111", "00000", "11111", "00000", "00000"])
_g("&", ["01100", "10010", "10100", "01000", "10101", "10010", "01101"])
_g("$", ["00100", "01111", "10100", "01110", "00101", "11110", "00100"])
_g("#", ["01010", "01010", "11111", "01010", "11111", "01010", "01010"])
_g("*", ["00000", "00100", "10101", "01110", "10101", "00100", "00000"])
_g("<", ["00010", "00100", "01000", "10000", "01000", "00100", "00010"])
_g(">", ["01000", "00100", "00010", "00001", "00010", "00100", "01000"])
_g("@", ["01110", "10001", "10111", "10101", "10110", "10000", "01110"])
_g("_", ["00000", "00000", "00000", "00000", "00000", "00000", "11111"])
_g("~", ["00000", "00000", "01001", "10110", "00000", "00000", "00000"])


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def wrap(s, max_chars):
    """Greedy word wrap; returns list of lines, each <= max_chars."""
    lines, cur = [], ""
    for word in s.split(" "):
        if not cur:
            cur = word
        elif len(cur) + 1 + len(word) <= max_chars:
            cur += " " + word
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, c)

    def hline(self, x, y, w, c):
        self.rect(x, y, w, 1, c)

    def vline(self, x, y, h, c):
        self.rect(x, y, 1, h, c)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err, x, y = dx - dy, x0, y0
        while True:
            self.set(x, y, c)
            if x == x1 and y == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy

    def disc(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, c)

    def ring(self, cx, cy, r, c):
        for a in range(360):
            import math
            x = int(cx + r * math.cos(math.radians(a)))
            y = int(cy + r * math.sin(math.radians(a)))
            self.set(x, y, c)

    _NORM = {"’": "'", "‘": "'", "“": '"', "”": '"', "—": "-",
             "–": "-", "·": ".", "…": ".", "é": "E", "ü": "U",
             "ö": "O", "ä": "A", "ñ": "N", "ç": "C"}

    def text(self, s, x, y, scale, c):
        cx = x
        for ch in s:
            ch = ch.upper()
            if ch not in F:
                ch = self._NORM.get(ch, "?")
            rows = F.get(ch, F["?"])
            for ry in range(7):
                for rx in range(5):
                    if rows[ry][rx] == "1":
                        self.rect(cx + rx * scale, y + ry * scale,
                                  scale, scale, c)
            cx += 6 * scale
        return cx

    def text_c(self, s, cx, y, scale, c):
        self.text(s, cx - text_w(s, scale) // 2, y, scale, c)

    def para(self, lines, x, y, scale, c, leading=2):
        yy = y
        for ln in lines:
            self.text(ln, x, yy, scale, c)
            yy += 7 * scale + leading
        return yy


# ---------------------------------------------------------------- PNG writer
def write_png(path, cv):
    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * cv.w * 3:(y + 1) * cv.w * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)

# ------------------------------------------------------------------- art
def art_bank(cv, x, y, w, h):
    """Central bank: pediment, columns, steps, big 6% on a coin."""
    cv.rect(x, y, w, h, (214, 228, 240))
    cv.rect(x, y + h - 26, w, 26, (168, 182, 198))
    cv.rect(x, y + h - 18, w, 3, NAVY2)
    # pediment
    for i in range(34):
        cv.hline(x + w // 2 - i, y + 8 + i // 2, 2 * i + 1, NAVY2)
    cv.rect(x + w // 2 - 46, y + 26, 92, 6, GOLD)
    # entablature band joining pediment to columns
    cv.rect(x + 18, y + 32, w - 36, 6, NAVY2)
    # columns
    for cx in (x + 30, x + w // 2 - 10, x + w - 54):
        cv.rect(cx, y + 38, 20, h - 66, PAPER)
        cv.rect(cx - 3, y + 36, 26, 4, NAVY2)
        cv.rect(cx - 3, y + h - 30, 26, 4, NAVY2)
    # coin with 6%
    cv.disc(x + w - 62, y + 30, 20, GOLD)
    cv.ring(x + w - 62, y + 30, 20, NAVY2)
    cv.text("6%", x + w - 76, y + 22, 2, NAVY)


def art_tanker(cv, x, y, w, h):
    """Oil tanker in a strait, mines in the water, smoke column."""
    cv.rect(x, y, w, h, SKY)
    cv.disc(x + w - 46, y + 22, 14, (240, 200, 90))
    cv.rect(x, y + h - 34, w, 34, (38, 90, 130))
    cv.rect(x, y + h - 30, w, 2, (120, 180, 210))
    # hull
    for i in range(18):
        cv.hline(x + 30 + i, y + h - 56 + i, w - 110 - 2 * i, RED)
    cv.rect(x + 30, y + h - 56, w - 110, 6, NAVY2)
    # containers
    for i, c in enumerate((GOLD, TEAL, GREEN, BLUE)):
        cv.rect(x + 52 + i * 52, y + h - 84, 46, 28, c)
        cv.rect(x + 52 + i * 52, y + h - 84, 46, 3, NAVY2)
    # funnel with smoke
    cv.rect(x + w - 92, y + h - 96, 22, 40, NAVY2)
    cv.disc(x + w - 80, y + h - 104, 8, GREY)
    cv.disc(x + w - 66, y + h - 112, 6, GREY)
    # mines
    for mx, my in ((x + 26, y + h - 14), (x + w - 30, y + h - 12)):
        cv.disc(mx, my, 5, INK)
        for dx, dy in ((-7, 0), (7, 0), (0, -7), (0, 7)):
            cv.line(mx, my, mx + dx, my + dy, INK)


def art_memorial(cv, x, y, w, h):
    """Dove over a draped coffin, flowers, sunrise over the Amazon."""
    cv.rect(x, y, w, h, (232, 214, 180))
    cv.disc(x + 96, y + 24, 16, (240, 200, 90))
    cv.rect(x, y + h - 30, w, 30, (52, 110, 60))
    cv.rect(x, y + h - 30, w, 3, GREEN)
    # coffin, draped
    cv.rect(x + w // 2 - 78, y + 44, 156, 26, NAVY2)
    cv.rect(x + w // 2 - 78, y + 44, 156, 6, GOLD)
    cv.rect(x + w // 2 - 78, y + 70, 156, 4, PAPER)
    # flowers on the coffin
    for fx in range(x + w // 2 - 60, x + w // 2 + 62, 18):
        cv.disc(fx, y + 57, 5, RED)
        cv.disc(fx, y + 57, 2, GOLD)
    # dove
    cv.disc(x + w - 70, y + 24, 9, NAVY2)
    cv.disc(x + w - 84, y + 18, 6, NAVY2)
    cv.line(x + w - 92, y + 16, x + w - 76, y + 22, NAVY2)
    cv.line(x + w - 62, y + 18, x + w - 52, y + 30, NAVY2)
    cv.text("134", x + 14, y + 12, 2, NAVY2)


def icon(cv, kind, x, y, s, bg, fg):
    """Small square icon for a secondary story."""
    cv.rect(x, y, s, s, bg)
    cv.rect(x, y, s, 2, fg)
    if kind == "chart":
        for i, hh in enumerate((10, 18, 14, 26)):
            cv.rect(x + 6 + i * 9, y + s - 8 - hh, 6, hh, fg)
    elif kind == "court":
        cv.rect(x + 8, y + 8, s - 16, 6, fg)
        cv.vline(x + s // 2, y + 14, 14, fg)
        cv.rect(x + s // 2 - 10, y + 26, 20, 5, fg)
    elif kind == "sun":
        cv.disc(x + s // 2, y + s // 2, 10, fg)
        for a in range(0, 360, 45):
            import math
            x1 = x + s // 2 + int(14 * math.cos(math.radians(a)))
            y1 = y + s // 2 + int(14 * math.sin(math.radians(a)))
            x2 = x + s // 2 + int(19 * math.cos(math.radians(a)))
            y2 = y + s // 2 + int(19 * math.sin(math.radians(a)))
            cv.line(x1, y1, x2, y2, fg)
    elif kind == "rocket":
        cv.line(x + s // 2, y + 6, x + s // 2, y + 26, fg)
        cv.line(x + s // 2 - 8, y + 22, x + s // 2, y + 8, fg)
        cv.line(x + s // 2 + 8, y + 22, x + s // 2, y + 8, fg)
        cv.disc(x + s // 2, y + 32, 4, RED)
    elif kind == "train":
        cv.rect(x + 10, y + 8, s - 20, 20, fg)
        cv.rect(x + 14, y + 12, 8, 6, bg)
        cv.rect(x + s - 22, y + 12, 8, 6, bg)
        cv.line(x + 8, y + 34, x + s - 8, y + 34, fg)
    elif kind == "coins":
        cv.disc(x + 14, y + 16, 9, fg)
        cv.disc(x + s - 14, y + s - 16, 9, fg)
        cv.text("$", x + 11, y + 12, 1, bg)
        cv.text("$", x + s - 17, y + s - 20, 1, bg)
    elif kind == "mic":
        cv.rect(x + s // 2 - 7, y + 8, 14, 16, fg)
        cv.rect(x + s // 2 - 2, y + 24, 4, 8, fg)
        cv.rect(x + s // 2 - 10, y + 32, 20, 3, fg)
    elif kind == "ball":
        cv.disc(x + s // 2, y + s // 2, 13, fg)
        cv.ring(x + s // 2, y + s // 2, 13, bg)
        cv.line(x + s // 2 - 13, y + s // 2, x + s // 2 + 13, y + s // 2, bg)
    elif kind == "globe":
        cv.disc(x + s // 2, y + s // 2, 13, fg)
        cv.line(x + s // 2, y + s // 2 - 13, x + s // 2, y + s // 2 + 13, bg)
        cv.line(x + s // 2 - 13, y + s // 2, x + s // 2 + 13, y + s // 2, bg)


# ------------------------------------------------------------------ content
# All strings are UPPER CASE; every story was verified with browser search
# as having happened, or first been reported, on Friday 4 December 2026.
HEADLINES = [
    ("ASIA . ECONOMY", "INDIA HIKES RATES IN ITS BIGGEST MOVE IN FOUR YEARS",
     "The Reserve Bank lifts its repo rate by 50 basis points to 6% as "
     "inflation tops its tolerance band; banks rally and borrowers face "
     "costlier loans. Governor Malhotra says rate cuts are off the table.",
     art_bank),
    ("MIDDLE EAST . ENERGY", "THREE TANKERS HIT BY MINES IN THE STRAIT OF HORMUZ",
     "Iran's Guards say three oil tankers struck mines in the world's "
     "busiest oil chokepoint, as US forces hit an Iranian sea drone laying "
     "mines there and Pakistan offers to host Iran-US talks.",
     art_tanker),
    ("SOUTH AMERICA . JUSTICE", "AFTER 134 YEARS, THE 'HUMAN ZOO' DEAD COME HOME",
     "The remains of six Kali'na and Arawak people, exhibited in a Paris "
     "'human zoo' in 1892, arrive in French Guiana for burial. Macron calls "
     "the return an act of justice and of truth.",
     art_memorial),
]

SECONDARY = [
    ("chart", "US JOBS FALL SHORT AS PAYROLLS DROP 6,000",
     "November payrolls fall against 90,000 expected; jobless rate 4.0%.",
     "NORTH AMERICA"),
    ("court", "APPEALS COURT CUTS YOON TERM TO 23 YEARS",
     "Ex-president's sentence cut over drone flights above North Korea.",
     "ASIA"),
    ("sun", "STRONGEST EL NINO ON RECORD TO LAST INTO 2027",
     "UN weather agency: near-100% chance it persists through March.",
     "CLIMATE"),
    ("rocket", "SPACEX LAUNCHES CANADA'S CHORUS RADAR PAIR",
     "Falcon 9 lifts off at 12:55 UTC; satellites see through cloud.",
     "SPACE"),
    ("train", "ITALY'S GENERAL STRIKE GROUNDS FLIGHTS",
     "24-hour walkout hits trains, planes and motorways; 70,000 flyers hit.",
     "EUROPE"),
    ("globe", "AT LEAST 62 KILLED IN PAPUA UNREST",
     "Indonesian police raise the toll after independence-day violence.",
     "OCEANIA"),
    ("coins", "BILLIONAIRES PASS 3,000 FOR THE FIRST TIME",
     "UBS counts 3,000-plus billionaires holding nearly $20 trillion.",
     "WEALTH"),
    ("sun", "SYDNEY SWELTERS AS HEATWAVE PEAKS AT 41.7C",
     "Airport hits 41.7C in the first major heatwave of the summer.",
     "AUSTRALIA"),
    ("mic", "DUTERTE TESTIFIES AT HER IMPEACHMENT TRIAL",
     "Philippine vice-president faces questions on unexplained wealth.",
     "ASIA"),
]

NUMBERS = [
    ("6%", "INDIA'S NEW REPO RATE"),
    ("23", "YEARS FOR YOON"),
    ("41.7C", "SYDNEY'S PEAK HEAT"),
    ("3,000", "BILLIONAIRES, A RECORD"),
]

TIMELINE = [
    ("07:01", "YOON SENTENCE CUT TO 23 YEARS"),
    ("08:54", "FIVE KILLED AT SAROV NUCLEAR CENTRE"),
    ("12:55", "SPACEX CHORUS LIFTS OFF"),
    ("13:30", "US PAYROLLS FALL 6,000"),
]

BRIEFS = [
    "PAKISTAN OFFERS TO HOST IRAN-US TALKS IN ISLAMABAD",
    "US FORCES STRIKE IRANIAN SEA DRONE LAYING MINES IN HORMUZ",
    "ISRAEL SAYS IT STRUCK ARMED SUSPECTS IN SOUTHERN SYRIA",
    "IRAN'S PRESIDENT SAYS TEHRAN IS READY FOR DIALOGUE WITH US",
    "HEZBOLLAH CALLS 'DAY OF RAGE' PROTESTS ACROSS LEBANON",
    "CHILD'S DEATH LAYS BARE MINE DANGERS IN SOUTHERN LEBANON",
    "CANADIAN PILOT DROPS LEAFLETS OVER HAVANA FOR FREE VOTE",
    "UN: KEEP HUMAN CONTROL OF ALL NUCLEAR WEAPONS, WARNS ON AI",
    "INTERNATIONAL FORCE COULD ENTER GAZA IN A MONTH, AP TOLD",
    "KLAY THOMPSON PASSES RAY ALLEN FOR 3RD ON NBA 3-POINT LIST",
    "HAALAND 2ND ON CITY SCORING LIST AS CITY BEAT LEEDS 2-0",
    "GULER FREE KICK ENDS MADRID'S 129-MATCH LALIGA DROUGHT",
    "OLYMPIC CHAMPION ELINOR BARKER RETIRES FROM CYCLING",
    "BRISTOL BEAT BATH 38-26 TO MOVE UP TO SECOND IN PREM",
    "BOURNEMOUTH HELD BY BRIGHTON; 11-MATCH WINNING RUN ENDS",
    "VATICAN PANEL: CHURCH 'GASLIGHTING' ABUSE VICTIMS",
    "TRUMP AT TSMC ARIZONA GROUNDBREAKING FOR $265BN CAMPUS",
    "KYIV MARKS A DAY OF MOURNING FOR ITS WAR DEAD",
    "GAMBIA VOTES SATURDAY AS BARROW SEEKS A THIRD TERM",
    "TECH GIANTS AGREE 10 AI RULES AFTER MEETING THE KING",
    "HOUTHIS SAY 94 AIR STRIKES HIT YEMEN IN 24 HOURS",
    "150 COMMERCIAL SHIPS ATTACKED IN 2026, IMO SAYS",
    "GRENADE WOUNDS THREE SOLDIERS IN BEIRUT PROTESTS",
    "RUSSIA SUMMONS UK AND FRENCH ENVOYS OVER FAKE CALL",
    "RUSSIA LOST 68,000 TROOPS IN NOVEMBER FOR 20 SQ KM",
    "UKRAINE DOWNS 44 OF 71 RUSSIAN DRONES OVERNIGHT",
    "WITKOFF AND KUSHNER MEET EUROPE ADVISERS ON PEACE",
    "HONG KONG CONVICTS FOUR OVER ABBY CHOI MURDER",
    "INDIAN MINISTER USES SLUR AGAINST MUSLIMS IN HOUSE",
    "ETHIOPIA'S ABIY SET TO BECOME PRESIDENT IN SHAKE-UP",
    "BITCOIN SLIDES TO $52,358 ON ENCRYPTION FEARS",
    "ASIAN SHARES RISE; KOSPI UP 2.7%, NIKKEI AT TOP",
    "ROME HOSPITALS START DRONE FLIGHTS FOR BLOOD",
    "CELINE DION ANNOUNCES FIRST UK SHOWS IN 8 YEARS",
]

N_STORIES = 3 + 9 + len(BRIEFS)
assert N_STORIES == 46, N_STORIES
assert len(BRIEFS) == 34

# ------------------------------------------------------------------ layout
MX = 24
CW = W - 2 * MX


def build():
    cv = Canvas(W, H, PAPER)
    # masthead
    cv.rect(0, 0, W, 104, NAVY)
    cv.rect(0, 104, W, 3, GOLD)
    cv.text_c("THE WORLD IN ONE PAGE", W // 2, 10, 1, GOLD)
    cv.text_c("FRIDAY 4 DECEMBER 2026", W // 2, 26, 4, PAPER)
    cv.text_c("46 STORIES . 6 CONTINENTS . ONE PAGE", W // 2, 66, 2, PAPER)
    cv.text_c("EVERY STORY ON THIS PAGE HAPPENED, OR WAS FIRST REPORTED, ON THIS DAY.",
              W // 2, 90, 1, LIGHT)

    # headlines: 3 columns
    y0, col_w, gap = 118, 312, 20
    for i, (tag, title, body, art) in enumerate(HEADLINES):
        x = MX + i * (col_w + gap)
        art(cv, x, y0, col_w, 92)
        cv.rect(x, y0 + 92, col_w, 2, RED)
        cv.text(tag, x, y0 + 100, 1, RED)
        tlines = wrap(title, 26)
        assert len(tlines) <= 2, (title, tlines)
        yy = cv.para(tlines, x, y0 + 112, 2, INK, leading=2)
        blines = wrap(body, 51)
        assert len(blines) <= 4, (title, blines)
        cv.para(blines, x, yy + 4, 1, INK, leading=2)
        cv.vline(x + col_w + gap // 2, y0, 216, RULE) if i < 2 else None
    cv.rect(MX, 344, CW, 2, NAVY)

    # secondary: 3 x 3
    sy = 356
    for r in range(3):
        for c in range(3):
            kind, title, body, region = SECONDARY[r * 3 + c]
            x = MX + c * (col_w + gap)
            y = sy + r * 68
            icon(cv, kind, x, y + 2, 44, LIGHT, NAVY2)
            tx = x + 54
            cv.text(region, tx, y, 1, TEAL)
            tlines = wrap(title, 40)
            assert len(tlines) <= 2, (title, tlines)
            yy = cv.para(tlines, tx, y + 11, 1, INK, leading=1)
            blines = wrap(body, 40)
            assert len(blines) <= 2, (title, blines)
            cv.para(blines, tx, yy + 1, 1, GREY, leading=1)
    cv.rect(MX, 566, CW, 2, NAVY)

    # numbers bar
    cv.rect(MX, 576, CW, 66, NAVY2)
    cv.text("BY THE NUMBERS", MX + 12, 584, 1, GOLD)
    for i, (num, lab) in enumerate(NUMBERS):
        x = MX + 170 + i * 210
        cv.text(num, x, 584, 3, PAPER)
        cv.text(lab, x, 616, 1, LIGHT)

    # UTC timeline
    cv.text("THE DAY IN UTC", MX, 656, 2, NAVY)
    cv.hline(MX, 676, CW, RULE)
    for i, (t, what) in enumerate(TIMELINE):
        x = MX + i * 244
        cv.text(t, x, 684, 2, RED)
        wlines = wrap(what, 38)
        assert len(wlines) <= 2, (what, wlines)
        cv.para(wlines, x, 706, 1, INK, leading=1)
        if i:
            cv.vline(x - 12, 684, 44, RULE)
    cv.rect(MX, 736, CW, 2, NAVY)

    # briefs: two columns of 17
    cv.text("ALSO ON 4 DECEMBER - 34 MORE STORIES", MX, 748, 2, NAVY)
    cv.hline(MX, 770, CW, RULE)
    bw = (CW - 24) // 2
    for i, b in enumerate(BRIEFS):
        col, row = divmod(i, 17)
        x = MX + col * (bw + 24)
        y = 780 + row * 12
        line = "%02d. %s" % (i + 1, b)
        assert len(line) <= 79, (len(line), line)
        cv.text(line, x, y, 1, INK)
    cv.rect(MX, 986, CW, 2, NAVY)

    # footer
    cv.text("SOURCES: REUTERS, AP, BBC, AL JAZEERA, BLOOMBERG, UN NEWS, "
            "SPACEFLIGHT NOW, THE HINDU, KHALEEJ TIMES.", MX, 994, 1, GREY)
    cv.text("DATE CHECK: ALL 46 STORIES HAPPENED OR WERE FIRST REPORTED ON "
            "FRIDAY 4 DECEMBER 2026. DISPUTED CLAIMS ARE ATTRIBUTED.",
            MX, 1006, 1, GREY)
    return cv


def main():
    cv = build()
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "entry.png")
    size = write_png(path, cv)
    print("wrote %s %d bytes %dx%d" % (path, size, W, H))


if __name__ == "__main__":
    main()
