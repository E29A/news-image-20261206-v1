#!/usr/bin/env python3
"""Deterministic broadsheet renderer for 6 December 2026 world news.

Writes a 1024x1024 RGB PNG (<= 1 MiB) to /output/entry.png using only Python
standard-library modules and pre-baked glyph bitmaps in assets/fonts.bin.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from news_data import BOTTOM_GLOBAL, LEAD_STORIES, SECTIONS, Story
from renderer import Canvas, Color, FontAtlas
from scenes import (
    scene_africa,
    scene_beirut,
    scene_doha,
    scene_eastasia_tech,
    scene_elnino,
    scene_europe_diplomacy,
    scene_f1_abudhabi,
    scene_fujian_tunnel,
    scene_gaza_flood,
    scene_hormuz,
    scene_rekodiq,
    scene_spacex,
    scene_ukraine_grid,
    scene_us_markets_storms,
    scene_world_map,
)

WIDTH = 1024
HEIGHT = 1024
PAPER: Color = (246, 241, 231)
CARD_BG: Color = (252, 249, 243)
LEAD_BG: Color = (250, 244, 233)
INK: Color = (20, 24, 31)
MUTED: Color = (72, 80, 94)
RULE: Color = (182, 174, 158)
CRIMSON: Color = (184, 30, 36)
NAVY: Color = (24, 52, 94)
AMBER_BG: Color = (212, 134, 22)
WHITE: Color = (252, 250, 246)


def draw_masthead(c: Canvas) -> None:
    """Render top broadsheet edition bar, title, and metadata strip."""
    c.fill_rect(8, 6, WIDTH - 16, 17, INK)
    c.draw_text(14, 9, "SUNDAY, 6 DECEMBER 2026  •  FINAL EDITION", "tag", WHITE)
    c.draw_text(
        WIDTH - 14,
        9,
        "40 STORIES  •  11 REGIONS  •  15 ILLUSTRATED SCENES",
        "tag",
        (242, 196, 78),
        align="right",
    )

    # Left & right ear-boxes flanking the masthead title
    c.draw_rect(8, 27, 136, 30, INK, 1)
    c.fill_rect(9, 28, 134, 12, CRIMSON)
    c.draw_text(76, 29, "LIVE WORLD BRIEF", "micro_b", WHITE, align="center")
    c.draw_text(76, 43, "6 DEC 2026 UTC", "tag", INK, align="center")

    c.draw_rect(WIDTH - 144, 27, 136, 30, INK, 1)
    c.fill_rect(WIDTH - 143, 28, 134, 12, NAVY)
    c.draw_text(WIDTH - 76, 29, "FINAL REFRESH", "micro_b", WHITE, align="center")
    c.draw_text(WIDTH - 76, 43, "UPDATED 7 DEC 08:10 WITA", "micro_b", CRIMSON, align="center")

    c.draw_text(WIDTH // 2, 23, "THE WORLD IN ONE DAY", "masthead", INK, align="center")

    c.fill_rect(8, 60, WIDTH - 16, 2, INK)
    c.fill_rect(8, 64, WIDTH - 16, 1, INK)
    c.draw_text(
        WIDTH // 2,
        67,
        "BROADSHEET SUMMARY  |  ALL CARRY-OVER DATES EXPLICITLY TAGGED  |  SOURCES VERIFIED",
        "micro_b",
        MUTED,
        align="center",
    )
    c.fill_rect(8, 78, WIDTH - 16, 1, RULE)


def draw_lead_tier(c: Canvas) -> None:
    """Render top tier with the 3 lead stories and large editorial scenes."""
    y0 = 82
    h = 242
    specs = [
        (8, 368, LEAD_STORIES[0], scene_hormuz, "lead1", CRIMSON),
        (384, 312, LEAD_STORIES[1], scene_doha, "lead2", NAVY),
        (704, 312, LEAD_STORIES[2], scene_rekodiq, "lead2", (132, 68, 30)),
    ]
    for idx, (lx, lw, item, scene_fn, h_font, accent) in enumerate(specs, start=1):
        c.fill_rect(lx, y0, lw, h, LEAD_BG)
        c.draw_rect(lx, y0, lw, h, RULE, 1)
        c.fill_rect(lx, y0, lw, 3, accent)

        # Tag bar
        ty = y0 + 6
        px = lx + 6
        pw = c.draw_pill(px, ty, f"LEAD {idx} • {item['region']}", "micro_b", accent, WHITE)
        px += pw + 4
        pw = c.draw_pill(px, ty, item["date_tag"], "micro_b", INK, WHITE)
        px += pw + 4
        if item["refresh"]:
            c.draw_pill(px, ty, "REFRESH", "micro_b", AMBER_BG, WHITE)

        # Scene
        sy = y0 + 21
        sw = lw - 12
        sh = 96
        scene_fn(c, lx + 6, sy, sw, sh)

        # Headline
        hy = sy + sh + 5
        c.set_clip(lx + 6, hy, lx + lw - 6, y0 + h - 4)
        h_lines = c.fonts.wrap_lines(h_font, item["headline"], lw - 12)
        lh_h = c.fonts.line_height(h_font) - 1
        for line in h_lines[:2]:
            c.draw_text(lx + 6, hy, line, h_font, INK)
            hy += lh_h

        # Bullets
        hy += 3
        b_lh = c.fonts.line_height("body") - 1
        for bullet in item["bullets"]:
            wrapped = c.fonts.wrap_lines("body", f"• {bullet}", lw - 12)
            for bl in wrapped:
                if hy + b_lh > y0 + h - 3:
                    break
                c.draw_text(lx + 6, hy, bl, "body", MUTED)
                hy += b_lh
            hy += 2
        c.reset_clip()

    c.fill_rect(8, 327, WIDTH - 16, 2, INK)
    c.fill_rect(8, 330, WIDTH - 16, 1, INK)


def draw_region_header(c: Canvas, x: int, y: int, w: int, title: str, bg: Color = NAVY) -> int:
    """Draw a compact uppercase region banner and return next y."""
    c.fill_rect(x, y, w, 15, bg)
    c.draw_text(x + 5, y + 1, title, "region", WHITE)
    return y + 17


def draw_story(c: Canvas, x: int, y: int, w: int, st: Story, max_y: int) -> int:
    """Render one dated, sourced story block and return next y."""
    if y + 24 > max_y:
        return y
    c.set_clip(x, y, x + w, max_y)
    # Top line: date pill + optional refresh pill + headline on same/next line
    px = x
    date_bg = CRIMSON if "6 DEC" in st.date_tag else (56, 66, 82)
    pw = c.draw_pill(px, y, st.date_tag, "micro_b", date_bg, WHITE, pad_x=3, pad_y=1)
    px += pw + 3
    if st.refresh:
        pw2 = c.draw_pill(px, y, "REFRESH", "micro_b", AMBER_BG, WHITE, pad_x=3, pad_y=1)
        px += pw2 + 4
    c.draw_text(px, y + 1, st.source, "micro", MUTED)

    cy = y + 11
    h_lh = c.fonts.line_height("body_b") - 1
    for line in c.fonts.wrap_lines("body_b", st.headline, w)[:2]:
        if cy + h_lh > max_y:
            break
        c.draw_text(x, cy, line, "body_b", INK)
        cy += h_lh

    b_lh = c.fonts.line_height("body") - 2
    for line in c.fonts.wrap_lines("body", st.summary, w)[:3]:
        if cy + b_lh > max_y:
            break
        c.draw_text(x, cy, line, "body", MUTED)
        cy += b_lh

    c.reset_clip()
    c.fill_rect(x, cy + 1, w, 1, RULE)
    return cy + 3


def draw_columns(c: Canvas) -> None:
    """Render the 4 broadsheet columns between y=334 and y=944."""
    top_y = 334
    bot_y = 944
    cols = [(8, 246), (262, 246), (516, 246), (770, 246)]

    # Vertical column dividers
    for cx in (258, 512, 766):
        c.fill_rect(cx, top_y, 1, bot_y - top_y, RULE)

    # --- COLUMN 1: Middle East (cont.), South Asia (cont.), Sub-Saharan Africa ---
    x, w = cols[0]
    y = draw_region_header(c, x, top_y, w, "MIDDLE EAST & GULF (CONT.)", CRIMSON)
    half = (w - 4) // 2
    scene_gaza_flood(c, x, y, half, 42)
    scene_beirut(c, x + half + 4, y, w - half - 4, 42)
    y += 45
    for st in SECTIONS["MIDDLE EAST & GULF"]:
        y = draw_story(c, x, y, w, st, bot_y)

    y += 2
    y = draw_region_header(c, x, y, w, "SOUTH ASIA (CONT.)", (132, 68, 30))
    for st in SECTIONS["SOUTH ASIA"]:
        y = draw_story(c, x, y, w, st, bot_y)

    y += 2
    y = draw_region_header(c, x, y, w, "SUB-SAHARAN AFRICA", (42, 92, 64))
    scene_africa(c, x, y, w, 40)
    y += 43
    for st in SECTIONS["SUB-SAHARAN AFRICA"]:
        y = draw_story(c, x, y, w, st, bot_y)

    # --- COLUMN 2: World Map, East Asia, Southeast Asia ---
    x, w = cols[1]
    y = draw_region_header(c, x, top_y, w, "WORLD HOTSPOTS • 11 REGIONS", INK)
    scene_world_map(c, x, y, w, 100)
    y += 103

    y = draw_region_header(c, x, y, w, "EAST ASIA", NAVY)
    scene_fujian_tunnel(c, x, y, half, 40)
    scene_eastasia_tech(c, x + half + 4, y, w - half - 4, 40)
    y += 43
    for st in SECTIONS["EAST ASIA"]:
        y = draw_story(c, x, y, w, st, bot_y)

    y += 2
    y = draw_region_header(c, x, y, w, "SOUTHEAST ASIA", (24, 102, 108))
    for st in SECTIONS["SOUTHEAST ASIA"]:
        y = draw_story(c, x, y, w, st, bot_y)

    # --- COLUMN 3: Western Europe, Eastern Europe, Oceania, Editorial Key ---
    x, w = cols[2]
    y = draw_region_header(c, x, top_y, w, "WESTERN & CENTRAL EUROPE", NAVY)
    scene_europe_diplomacy(c, x, y, w, 46)
    y += 49
    for st in SECTIONS["WESTERN & CENTRAL EUROPE"]:
        y = draw_story(c, x, y, w, st, bot_y)

    y += 2
    y = draw_region_header(c, x, y, w, "EASTERN EUROPE & RUSSIA", (94, 42, 62))
    scene_ukraine_grid(c, x, y, w, 46)
    y += 49
    for st in SECTIONS["EASTERN EUROPE & RUSSIA"]:
        y = draw_story(c, x, y, w, st, bot_y)

    y += 2
    y = draw_region_header(c, x, y, w, "OCEANIA & PACIFIC", (24, 102, 108))
    for st in SECTIONS["OCEANIA & PACIFIC"]:
        y = draw_story(c, x, y, w, st, bot_y)

    # Editorial Date & Refresh Guide Card in remaining Col 3 space
    if y + 58 <= bot_y:
        box_h = bot_y - y - 2
        c.fill_rect(x, y + 2, w, box_h, CARD_BG)
        c.draw_rect(x, y + 2, w, box_h, INK, 1)
        c.draw_text(x + 6, y + 5, "EDITION GUIDE & DATE LEGEND", "tag", INK)
        c.draw_pill(x + 6, y + 18, "6 DEC", "micro_b", CRIMSON, WHITE, pad_x=3, pad_y=1)
        c.draw_text(x + 42, y + 18, "Active 6 Dec UTC day event", "micro", MUTED)
        c.draw_pill(x + 6, y + 32, "3-5 DEC", "micro_b", (56, 66, 82), WHITE, pad_x=3, pad_y=1)
        c.draw_text(x + 48, y + 32, "Carry-over dated to original day", "micro", MUTED)
        c.draw_pill(x + 6, y + 46, "FINAL", "micro_b", AMBER_BG, WHITE, pad_x=3, pad_y=1)
        c.draw_text(x + 42, y + 46, "Refreshed after 6 Dec UTC day closed", "micro", CRIMSON)
        if box_h >= 72:
            c.draw_text(x + 6, y + 61, "No unconfirmed figures; stdlib deterministic.", "micro", MUTED)

    # --- COLUMN 4: North America, Latin America & Caribbean ---
    x, w = cols[3]
    y = draw_region_header(c, x, top_y, w, "NORTH AMERICA", NAVY)
    scene_us_markets_storms(c, x, y, w, 46)
    y += 49
    for st in SECTIONS["NORTH AMERICA"]:
        y = draw_story(c, x, y, w, st, bot_y)

    y += 2
    y = draw_region_header(c, x, y, w, "LATIN AMERICA & CARIBBEAN", (42, 92, 64))
    for st in SECTIONS["LATIN AMERICA & CARIBBEAN"]:
        y = draw_story(c, x, y, w, st, bot_y)

    if y + 44 <= bot_y:
        box_h = bot_y - y - 2
        c.fill_rect(x, y + 2, w, box_h, CARD_BG)
        c.draw_rect(x, y + 2, w, box_h, INK, 1)
        c.fill_rect(x, y + 2, w, 3, CRIMSON)
        c.draw_text(x + 6, y + 8, "COVERAGE AT A GLANCE (FINAL)", "tag", INK)
        c.draw_text(x + 6, y + 21, "• 40 verified stories across 11 global regions", "micro", MUTED)
        c.draw_text(x + 6, y + 32, "• 3 lead dispatches + 15 editorial scenes", "micro", MUTED)
        if box_h >= 56:
            c.draw_text(x + 6, y + 43, "• 8 developing items refreshed to final", "micro", CRIMSON)


def draw_bottom_strip(c: Canvas) -> None:
    """Render the bottom Global Climate, Spaceflight & Sport strip (y=948..1018)."""
    c.fill_rect(8, 946, WIDTH - 16, 2, INK)
    y0 = 951
    h = 66
    card_w = 330
    gap = 9
    scene_fns = [scene_elnino, scene_spacex, scene_f1_abudhabi]
    accents = [CRIMSON, NAVY, (132, 68, 30)]

    for i, st in enumerate(BOTTOM_GLOBAL):
        cx = 8 + i * (card_w + gap)
        c.fill_rect(cx, y0, card_w, h, CARD_BG)
        c.draw_rect(cx, y0, card_w, h, RULE, 1)
        c.fill_rect(cx, y0, card_w, 2, accents[i])

        # Mini-scene on left
        scene_fns[i](c, cx + 4, y0 + 5, 72, h - 10)

        # Text on right
        tx = cx + 82
        tw = card_w - 86
        c.set_clip(tx, y0 + 4, cx + card_w - 3, y0 + h - 3)
        px = tx
        date_bg = CRIMSON if "6 DEC" in st.date_tag else (56, 66, 82)
        pw = c.draw_pill(px, y0 + 5, f"{st.region.upper()} • {st.date_tag}", "micro_b", date_bg, WHITE, pad_x=3, pad_y=1)
        px += pw + 4
        if st.refresh:
            c.draw_pill(px, y0 + 5, "REFRESH", "micro_b", AMBER_BG, WHITE, pad_x=3, pad_y=1)

        ty = y0 + 18
        c.draw_text(tx, ty, st.headline, "body_b", INK)
        ty += 12
        b_lh = c.fonts.line_height("body") - 2
        for line in c.fonts.wrap_lines("body", st.summary, tw)[:2]:
            c.draw_text(tx, ty, line, "body", MUTED)
            ty += b_lh
        c.draw_text(tx, y0 + h - 11, f"Source: {st.source}", "micro", MUTED)
        c.reset_clip()


def render_broadsheet(out_path: Path) -> None:
    """Render the full 1024x1024 news broadsheet PNG deterministically."""
    root = Path(__file__).resolve().parent
    fonts = FontAtlas(root / "assets" / "fonts.bin")
    c = Canvas(WIDTH, HEIGHT, PAPER, fonts)

    draw_masthead(c)
    draw_lead_tier(c)
    draw_columns(c)
    draw_bottom_strip(c)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(c.to_png_bytes())


def main() -> None:
    parser = argparse.ArgumentParser(description="Render 6 Dec 2026 world news broadsheet PNG.")
    default_out = str(Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png")
    parser.add_argument("--out", default=default_out, help="Output PNG path")
    args = parser.parse_args()
    render_broadsheet(Path(args.out))


if __name__ == "__main__":
    main()
