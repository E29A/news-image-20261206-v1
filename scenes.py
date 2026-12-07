"""Procedural vector-editorial scenes for the 6 December 2026 broadsheet.

Uses only Canvas primitives (polygons, lines, circles, gradients) for deterministic,
thumbnail-legible editorial illustrations.
"""

from __future__ import annotations

import math
from renderer import Canvas, Color

INK: Color = (20, 24, 31)
BORDER: Color = (45, 52, 64)
CREAM: Color = (246, 241, 231)
CRIMSON: Color = (188, 34, 38)
AMBER: Color = (224, 146, 36)
GOLD: Color = (242, 196, 78)
NAVY: Color = (24, 52, 94)
TEAL: Color = (28, 108, 128)
SKY_LIGHT: Color = (186, 212, 232)
WHITE: Color = (250, 248, 244)
SLATE: Color = (84, 94, 108)


def _frame(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    c.reset_clip()
    c.draw_rect(x, y, w, h, BORDER, 1)


def scene_hormuz(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """Lead 1: Strait of Hormuz tankers ablaze & US F-16 pilot drone-boat rescue."""
    c.set_clip_rect(x, y, w, h)
    # Dusk sky & deep gulf sea
    sky_h = int(h * 0.46)
    c.fill_gradient_v(x, y, w, sky_h, (28, 36, 56), (94, 68, 72))
    c.fill_gradient_v(x, y + sky_h, w, h - sky_h, (18, 66, 92), (10, 36, 58))
    # Strait coastlines (Iran north ridge & Musandam/Oman south peninsula)
    c.fill_polygon(
        [(x, y + sky_h), (x + 65, y + sky_h - 22), (x + 150, y + sky_h - 14),
         (x + 210, y + sky_h - 28), (x + 275, y + sky_h - 10), (x + 290, y + sky_h)],
        (122, 98, 74),
    )
    c.fill_polygon(
        [(x + w - 95, y + h), (x + w - 55, y + sky_h + 18), (x + w, y + sky_h + 8), (x + w, y + h)],
        (138, 114, 84),
    )
    # Smoke plumes from 3 burning tankers
    for idx, (tx, ty) in enumerate([(x + 70, y + sky_h + 22), (x + 148, y + sky_h + 34), (x + 222, y + sky_h + 18)]):
        for s in range(5):
            r = 7 + s * 3
            c.fill_circle(tx + 8 + s * 9, ty - 14 - s * 10, r, (52, 54, 60), 0.75 - s * 0.1)
        # Tanker hull
        c.fill_polygon(
            [(tx - 24, ty), (tx + 26, ty), (tx + 20, ty + 9), (tx - 20, ty + 9)],
            (32, 36, 44),
        )
        c.fill_rect(tx - 16, ty - 6, 9, 6, (210, 214, 220))
        # Fire burst
        c.fill_circle(tx + 4, ty - 4, 8, CRIMSON, 0.95)
        c.fill_circle(tx + 4, ty - 5, 4.5, GOLD, 0.95)
        if idx == 1:
            c.draw_line(tx - 20, ty + 13, tx + 24, ty + 13, (120, 190, 220), 1.0, 0.6)

    # US F-16 eject parachute & unmanned drone rescue vessel on right
    px, py = x + w - 72, y + 26
    c.fill_polygon(
        [(px - 14, py), (px - 7, py - 11), (px + 7, py - 11), (px + 14, py)],
        (235, 110, 40),
    )
    c.draw_line(px - 12, py, px, py + 18, WHITE, 0.9, 0.85)
    c.draw_line(px + 12, py, px, py + 18, WHITE, 0.9, 0.85)
    c.fill_circle(px, py + 19, 2.5, GOLD)
    # Unmanned drone boat
    bx, by = x + w - 68, y + h - 18
    c.draw_circle(bx, by + 2, 16, (90, 210, 235), 1.0, 0.45)
    c.fill_polygon([(bx - 16, by), (bx + 18, by), (bx + 12, by + 7), (bx - 12, by + 7)], WHITE)
    c.fill_rect(bx - 4, by - 5, 7, 5, AMBER)
    c.draw_text(x + 6, y + 4, "STRAIT OF HORMUZ / OMAN", "micro_b", GOLD)
    _frame(c, x, y, w, h)


def scene_doha(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """Lead 2: 24th Doha Forum hall, UN globe, 126-nation arc & diplomatic standoff."""
    c.set_clip_rect(x, y, w, h)
    c.fill_gradient_v(x, y, w, h, (22, 42, 74), (48, 78, 116))
    # Architectural Doha arches
    for i in range(5):
        ax = x + 22 + i * 56
        c.draw_circle(ax + 24, y + h - 22, 26, (212, 174, 96), 2.0, 0.45)
    # Central golden auditorium glow
    c.fill_circle(x + w // 2, y + h // 2 - 4, 42, (236, 186, 82), 0.22)
    # UN-style globe emblem
    gx, gy = x + w // 2, y + 40
    c.draw_circle(gx, gy, 22, (165, 206, 240), 1.4, 0.85)
    c.draw_circle(gx, gy, 13, (165, 206, 240), 1.0, 0.7)
    c.draw_line(gx - 22, gy, gx + 22, gy, (165, 206, 240), 1.0, 0.7)
    c.draw_line(gx, gy - 22, gx, gy + 22, (165, 206, 240), 1.0, 0.7)
    # Diplomatic floor & opposing podiums
    c.fill_rect(x, y + h - 24, w, 24, (18, 28, 46))
    c.fill_rect(x + 48, y + h - 42, 26, 18, (184, 146, 76))
    c.fill_rect(x + w - 74, y + h - 42, 26, 18, (184, 146, 76))
    # Delegate silhouettes
    c.fill_circle(x + 61, y + h - 50, 5, WHITE)
    c.fill_circle(x + w - 61, y + h - 50, 5, WHITE)
    # 126-nation delegate dots along base
    for dx in range(x + 14, x + w - 10, 11):
        c.fill_circle(dx, y + h - 10, 2.2, GOLD if (dx // 11) % 3 == 0 else (150, 185, 220))
    # Red impasse line between podiums
    c.draw_line(x + 88, y + h - 34, x + w - 88, y + h - 34, CRIMSON, 2.0, 0.9)
    c.draw_text(x + 6, y + 4, "24TH DOHA FORUM • 126 NATIONS", "micro_b", GOLD)
    _frame(c, x, y, w, h)


def scene_rekodiq(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """Lead 3: Balochistan Reko Diq copper-gold mine siege in Chagai mountains."""
    c.set_clip_rect(x, y, w, h)
    c.fill_gradient_v(x, y, w, h, (62, 44, 52), (186, 116, 68))
    # Chagai desert peaks
    c.fill_polygon(
        [(x, y + h), (x, y + 46), (x + 56, y + 22), (x + 118, y + 42),
         (x + 188, y + 18), (x + 252, y + 38), (x + w, y + 26), (x + w, y + h)],
        (106, 72, 54),
    )
    # Terraced copper-gold open-pit steps
    for step in range(4):
        sy = y + h - 42 + step * 9
        inset = step * 16
        c.fill_polygon(
            [(x + 24 + inset, sy), (x + w - 58 - inset, sy),
             (x + w - 64 - inset, sy + 7), (x + 30 + inset, sy + 7)],
            lerp_step := (164 - step * 16, 112 - step * 12, 64 - step * 6),
        )
    # Mine headframe & camp tower
    tx = x + w - 54
    c.draw_line(tx, y + h - 10, tx + 10, y + 32, (235, 226, 210), 1.8)
    c.draw_line(tx + 20, y + h - 10, tx + 10, y + 32, (235, 226, 210), 1.8)
    c.draw_line(tx + 3, y + 54, tx + 17, y + 54, (235, 226, 210), 1.5)
    c.fill_rect(tx + 5, y + 28, 10, 6, GOLD)
    # Security cordon & 8-hostage memorial markers
    c.draw_line(x + 8, y + h - 10, x + w - 8, y + h - 10, CRIMSON, 2.2)
    for k in range(8):
        c.fill_circle(x + 16 + k * 14, y + h - 18, 2.6, WHITE)
    c.draw_text(x + 6, y + 4, "REKO DIQ • BALOCHISTAN", "micro_b", WHITE)
    _frame(c, x, y, w, h)


def _geo_to_px(lon: float, lat: float, x: int, y: int, w: int, h: int) -> tuple[float, float]:
    px = x + (lon + 180.0) / 360.0 * w
    py = y + (82.0 - lat) / 145.0 * h
    return (px, py)


def scene_world_map(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """World hotspot map with 11 region markers and El Nino equatorial band."""
    c.set_clip_rect(x, y, w, h)
    c.fill_rect(x, y, w, h, (216, 229, 240))
    # Equatorial Super El Nino warm Pacific band
    eq_y = _geo_to_px(0, 0, x, y, w, h)[1]
    c.fill_rect_alpha(x, int(eq_y - 6), int(w * 0.42), 12, AMBER, 0.35)
    # Graticule lines
    for lon in (-120, -60, 0, 60, 120):
        gx, _ = _geo_to_px(lon, 0, x, y, w, h)
        c.draw_line(gx, y, gx, y + h, (186, 204, 218), 0.7)
    for lat in (-30, 0, 30, 60):
        _, gy = _geo_to_px(0, lat, x, y, w, h)
        c.draw_line(x, gy, x + w, gy, (186, 204, 218), 0.7)

    continents = [
        # North America
        [(-166, 65), (-140, 70), (-95, 70), (-62, 54), (-76, 40), (-82, 26), (-98, 20), (-86, 12), (-105, 20), (-124, 38), (-136, 56)],
        # Greenland
        [(-52, 78), (-24, 78), (-34, 62), (-50, 64)],
        # South America
        [(-78, 11), (-62, 10), (-36, -6), (-40, -22), (-56, -36), (-68, -54), (-75, -45), (-72, -16), (-80, -4)],
        # Europe
        [(-10, 37), (-8, 52), (4, 54), (10, 58), (24, 68), (42, 66), (48, 48), (32, 44), (24, 38), (12, 42), (4, 43)],
        # Africa
        [(-17, 15), (-5, 35), (12, 34), (32, 31), (42, 12), (51, 11), (40, -10), (34, -26), (20, -35), (12, -18), (9, 4), (-8, 5)],
        # Asia + Arabian Peninsula + India + SE Asia mainland
        [(34, 36), (48, 46), (62, 68), (120, 72), (168, 66), (142, 52), (130, 40), (122, 30), (108, 14), (102, 2), (96, 16), (88, 22), (78, 8), (68, 24), (56, 25), (48, 30), (36, 28)],
        # Maritime SE Asia + Japan
        [(130, 32), (142, 44), (145, 42), (136, 33)],
        [(96, 5), (105, -6), (118, -8), (116, 4)],
        [(120, 18), (126, 16), (126, 7), (120, 9)],
        # Australia + NZ
        [(114, -22), (132, -12), (152, -24), (148, -38), (128, -33), (115, -34)],
        [(168, -46), (178, -37), (176, -42)],
    ]
    land: Color = (164, 156, 134)
    for poly in continents:
        pts = [_geo_to_px(lon, lat, x, y, w, h) for lon, lat in poly]
        c.fill_polygon(pts, land)
        c.draw_polyline(pts, (124, 116, 98), 0.7, closed=True)

    # 11 Hotspot markers across all regions
    pins = [
        (56, 26, CRIMSON),    # 1 Hormuz/Oman
        (51, 25, CRIMSON),    # 2 Doha
        (63, 29, CRIMSON),    # 3 Balochistan
        (120, 27, CRIMSON),   # 4 Fujian / East Asia
        (35, 33, CRIMSON),    # 5 Gaza / Beirut / Israel
        (36, 56, NAVY),       # 6 Tver / Kaniv
        (-97, 33, NAVY),      # 7 US / Nasdaq / Storms
        (-65, -20, NAVY),     # 8 LatAm
        (29, -3, CRIMSON),    # 9 DRC Uvira / Nigeria Plateau
        (127, 2, AMBER),      # 10 Indonesia / Philippines
        (178, -18, TEAL),     # 11 Fiji / NZ
    ]
    for lon, lat, pcol in pins:
        px, py = _geo_to_px(lon, lat, x, y, w, h)
        c.fill_circle(px, py, 3.6, pcol)
        c.draw_circle(px, py, 4.2, WHITE, 0.9)
    c.draw_text(x + 4, y + h - 11, "11 REGIONS • HOTSPOTS & EL NINO BAND", "micro_b", INK)
    _frame(c, x, y, w, h)


def scene_gaza_flood(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """Gaza: 12 displacement camps flooded by winter storms."""
    c.set_clip_rect(x, y, w, h)
    c.fill_gradient_v(x, y, w, h, (56, 68, 86), (112, 128, 146))
    # Storm clouds
    for cx in (x + 22, x + 52, x + 84):
        c.fill_circle(cx, y + 10, 12, (42, 50, 64))
    # Rain streaks
    for rx in range(x + 8, x + w - 4, 11):
        c.draw_line(rx, y + 14, rx - 6, y + 32, (176, 210, 236), 0.9, 0.7)
    # Flood water
    c.fill_rect(x, y + h - 16, w, 16, (34, 88, 134))
    # Tents in floodwater
    for tx in (x + 24, x + 58, x + 90):
        c.fill_polygon([(tx - 14, y + h - 10), (tx, y + h - 26), (tx + 14, y + h - 10)], (228, 220, 200))
        c.draw_line(tx - 15, y + h - 10, tx + 15, y + h - 10, (125, 196, 240), 1.1)
    c.draw_text(x + 4, y + 2, "GAZA FLOODS", "micro_b", WHITE)
    _frame(c, x, y, w, h)


def scene_beirut(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """Lebanon: Beirut night protests & clashes entering day 5."""
    c.set_clip_rect(x, y, w, h)
    c.fill_gradient_v(x, y, w, h, (20, 24, 38), (58, 34, 44))
    # Beirut skyline blocks
    for bx, bh in [(x + 6, 26), (x + 24, 34), (x + 44, 22), (x + 64, 36), (x + 86, 28), (x + 102, 20)]:
        c.fill_rect(bx, y + h - bh - 6, 14, bh, (30, 34, 46))
    # Protest flares
    for fx, fy in [(x + 34, y + h - 12), (x + 74, y + h - 14)]:
        c.fill_circle(fx, fy, 11, CRIMSON, 0.45)
        c.fill_circle(fx, fy, 4, GOLD)
        c.draw_line(fx, fy, fx + 5, fy - 14, AMBER, 1.4)
    c.fill_rect(x, y + h - 8, w, 8, (18, 20, 26))
    c.draw_text(x + 4, y + 2, "BEIRUT DAY 6", "micro_b", GOLD)
    _frame(c, x, y, w, h)


def scene_africa(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """DR Congo Uvira fighting & Nigeria Plateau raids."""
    c.set_clip_rect(x, y, w, h)
    c.fill_gradient_v(x, y, w, h, (74, 52, 42), (176, 118, 66))
    # Great Lakes / Kivu hills & water
    c.fill_polygon(
        [(x, y + h - 10), (x + 48, y + 18), (x + 112, y + 28), (x + 170, y + 14), (x + w, y + 26), (x + w, y + h - 10)],
        (86, 68, 48),
    )
    c.fill_rect(x, y + h - 12, w, 12, (36, 78, 108))
    # Displaced silhouettes moving toward Burundi border
    for i in range(6):
        px = x + 22 + i * 20
        c.fill_circle(px, y + h - 18, 2.5, WHITE)
        c.fill_rect(px - 2, y + h - 15, 4, 6, (226, 214, 190))
    # Conflict alert burst
    c.fill_circle(x + w - 34, y + 20, 9, CRIMSON, 0.8)
    c.draw_circle(x + w - 34, y + 20, 14, GOLD, 1.0, 0.7)
    c.draw_text(x + 5, y + 3, "UVIRA (DRC) & PLATEAU (NGA)", "micro_b", WHITE)
    _frame(c, x, y, w, h)


def scene_fujian_tunnel(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """China: Fujian Jikeng Tunnel blaze kills 26."""
    c.set_clip_rect(x, y, w, h)
    c.fill_gradient_v(x, y, w, h, (40, 48, 56), (76, 84, 92))
    # Mountain & highway tunnel portal
    c.fill_polygon([(x, y + h), (x + 26, y + 10), (x + 88, y + 8), (x + w, y + h)], (56, 74, 58))
    c.fill_circle(x + w // 2, y + h - 10, 22, (20, 22, 26))
    c.fill_rect(x + w // 2 - 22, y + h - 10, 44, 10, (20, 22, 26))
    # Fire inside portal & rising smoke
    c.fill_circle(x + w // 2, y + h - 12, 10, CRIMSON)
    c.fill_circle(x + w // 2, y + h - 12, 5, GOLD)
    for s in range(4):
        c.fill_circle(x + w // 2 + 8 + s * 7, y + 20 - s * 4, 6 + s * 2, (46, 48, 52), 0.7)
    c.draw_text(x + 4, y + 2, "FUJIAN TUNNEL", "micro_b", WHITE)
    _frame(c, x, y, w, h)


def scene_eastasia_tech(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """East Asia: South Korea $1T AI chip exports & subsea cables."""
    c.set_clip_rect(x, y, w, h)
    c.fill_gradient_v(x, y, w, h, (16, 32, 62), (26, 62, 104))
    # Microchip die
    cx, cy = x + 36, y + 26
    c.fill_rect(cx - 14, cy - 11, 28, 22, (28, 42, 66))
    c.draw_rect(cx - 14, cy - 11, 28, 22, GOLD, 1)
    c.fill_rect(cx - 7, cy - 5, 14, 10, GOLD)
    for p in range(-10, 11, 5):
        c.draw_line(cx + p, cy - 15, cx + p, cy - 11, GOLD, 1.0)
        c.draw_line(cx + p, cy + 11, cx + p, cy + 15, GOLD, 1.0)
    # Subsea fiber cable arc
    pts = [(x + 56 + k * 8, y + 38 - math.sin(k * 0.5) * 6) for k in range(8)]
    c.draw_polyline(pts, (90, 210, 240), 1.6)
    c.draw_text(x + 76, y + 15, "$1T", "tag", GOLD)
    c.draw_text(x + 4, y + 2, "AI CHIPS / CABLES", "micro_b", WHITE)
    _frame(c, x, y, w, h)


def scene_europe_diplomacy(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """Western Europe: Forged Macron-Burnham call & France 50% Russian visa cut."""
    c.set_clip_rect(x, y, w, h)
    c.fill_rect(x, y, w, h, (232, 226, 212))
    # Left: Forged transcript page
    c.fill_rect(x + 12, y + 6, 86, h - 12, WHITE)
    c.draw_rect(x + 12, y + 6, 86, h - 12, SLATE, 1)
    for ly in range(y + 14, y + h - 12, 6):
        c.draw_line(x + 18, ly, x + 88, ly, (165, 172, 182), 1.0)
    c.fill_rect(x + 22, y + 17, 64, 13, CRIMSON)
    c.draw_text(x + 54, y + 19, "FORGED CALL", "micro_b", WHITE, align="center")
    # Right: Passport & 50% visa cut
    px = x + 126
    c.fill_rect(px, y + 6, 96, h - 12, NAVY)
    c.draw_rect(px, y + 6, 96, h - 12, GOLD, 1)
    c.draw_line(px - 2, y + h - 8, px + 98, y + 8, CRIMSON, 2.2)
    c.fill_rect(px + 8, y + 10, 80, 24, (18, 40, 76))
    c.draw_text(px + 48, y + 11, "SCHENGEN VISA", "micro_b", GOLD, align="center")
    c.draw_text(px + 48, y + 22, "-50% BY 2027", "tag", WHITE, align="center")
    _frame(c, x, y, w, h)


def scene_ukraine_grid(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """Eastern Europe: Redkino fuel plant strike in Tver & Kaniv hydro grid."""
    c.set_clip_rect(x, y, w, h)
    c.fill_gradient_v(x, y, w, h, (32, 40, 56), (68, 78, 94))
    # Fuel storage tanks (Tver)
    for tx in (x + 24, x + 58):
        c.fill_rect(tx, y + 20, 26, h - 24, (148, 156, 166))
        c.draw_rect(tx, y + 20, 26, h - 24, INK, 1)
    c.fill_circle(x + 48, y + 20, 10, CRIMSON)
    c.fill_circle(x + 48, y + 20, 5, GOLD)
    # Power pylon & Kaniv water (right)
    px = x + 168
    c.draw_line(px, y + h - 8, px + 14, y + 10, (220, 226, 232), 1.5)
    c.draw_line(px + 28, y + h - 8, px + 14, y + 10, (220, 226, 232), 1.5)
    c.draw_line(px - 4, y + 22, px + 32, y + 22, (220, 226, 232), 1.4)
    c.fill_rect(x + 112, y + h - 10, w - 112, 10, (36, 86, 126))
    c.draw_text(x + 6, y + 3, "TVER PLANT & KANIV GRID", "micro_b", GOLD)
    _frame(c, x, y, w, h)


def scene_us_markets_storms(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """North America: Nasdaq 23/5 overnight trading launch & US Flood Watches / CA storms."""
    c.set_clip_rect(x, y, w, h)
    half = w // 2
    # Left: 23/5 Market Ticker
    c.fill_rect(x, y, half, h, (16, 30, 26))
    pts = [(x + 8 + i * 13, y + h - 10 - int((math.sin(i * 0.9) + 1.2) * 10)) for i in range(9)]
    c.draw_polyline(pts, (62, 214, 128), 1.8)
    c.draw_text(x + 6, y + 3, "NASDAQ 23/5", "micro_b", GOLD)
    # Right: Atmospheric River & Flood Watch
    c.fill_gradient_v(x + half, y, w - half, h, (38, 62, 92), (24, 96, 134))
    c.draw_circle(x + half + 36, y + 22, 14, (158, 212, 240), 1.5)
    c.draw_circle(x + half + 36, y + 22, 7, WHITE, 1.2)
    c.fill_rect(x + half, y + h - 12, w - half, 12, (20, 74, 118))
    c.draw_text(x + half + 6, y + 3, "FLOOD WATCH", "micro_b", WHITE)
    c.draw_line(x + half, y, x + half, y + h, BORDER, 1.0)
    _frame(c, x, y, w, h)


def scene_elnino(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """Global Climate: WMO record Super El Nino persisting into Mar 2027."""
    c.set_clip_rect(x, y, w, h)
    c.fill_gradient_v(x, y, w, h, (26, 48, 82), (42, 74, 114))
    cx, cy = x + w // 2, y + h // 2 + 2
    c.fill_circle(cx, cy, 20, (56, 116, 168))
    c.fill_rect(cx - 19, cy - 5, 38, 10, CRIMSON)
    c.fill_rect(cx - 14, cy - 3, 28, 6, AMBER)
    c.draw_circle(cx, cy, 20, WHITE, 1.0)
    c.draw_text(x + 4, y + 2, "EL NINO", "micro_b", GOLD)
    _frame(c, x, y, w, h)


def scene_spacex(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """Spaceflight: SpaceX Falcon 9 NROL-132 night launch & 21st booster landing."""
    c.set_clip_rect(x, y, w, h)
    c.fill_gradient_v(x, y, w, h, (12, 16, 30), (28, 38, 68))
    # Stars
    for sx, sy in [(x + 12, y + 12), (x + 56, y + 10), (x + 62, y + 28), (x + 18, y + 34)]:
        c.fill_circle(sx, sy, 1.2, WHITE)
    # Orbital arc & rocket plume
    rx, ry = x + 46, y + 25
    c.fill_polygon([(rx - 3, ry + 10), (rx + 3, ry + 10), (rx, ry + 26)], AMBER)
    c.fill_polygon([(rx - 1.5, ry + 10), (rx + 1.5, ry + 10), (rx, ry + 20)], GOLD)
    c.fill_rect(rx - 2, ry - 8, 4, 18, WHITE)
    c.fill_polygon([(rx - 2, ry - 8), (rx + 2, ry - 8), (rx, ry - 14)], CRIMSON)
    c.draw_text(x + 4, y + 2, "NROL-132", "micro_b", GOLD)
    _frame(c, x, y, w, h)


def scene_f1_abudhabi(c: Canvas, x: int, y: int, w: int, h: int) -> None:
    """Global Sport: F1 Abu Dhabi season finale at Yas Marina."""
    c.set_clip_rect(x, y, w, h)
    c.fill_gradient_v(x, y, w, h, (38, 28, 64), (168, 78, 54))
    # Track asphalt
    c.fill_rect(x, y + h - 18, w, 18, (34, 38, 46))
    c.draw_line(x, y + h - 18, x + w, y + h - 18, CRIMSON, 1.6)
    # F1 car silhouette
    cy = y + h - 11
    c.fill_polygon([(x + 14, cy), (x + 56, cy), (x + 48, cy - 6), (x + 22, cy - 6)], CRIMSON)
    c.fill_circle(x + 22, cy, 4, INK)
    c.fill_circle(x + 48, cy, 4, INK)
    # Checkered flag motif on right
    for r in range(3):
        for col_i in range(4):
            c.fill_rect(x + w - 22 + col_i * 4, y + 6 + r * 4, 4, 4, WHITE if (r + col_i) % 2 == 0 else INK)
    c.draw_text(x + 4, y + 2, "F1 FINALE", "micro_b", GOLD)
    _frame(c, x, y, w, h)
