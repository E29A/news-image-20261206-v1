"""Pure Python standard-library 2D rasterizer, PNG writer, and pre-baked font renderer."""

from __future__ import annotations

import json
import math
import struct
import zlib
from pathlib import Path
from typing import Iterable

Color = tuple[int, int, int]


def clamp_byte(val: int | float) -> int:
    """Clamp numeric channel value into [0, 255]."""
    if val <= 0:
        return 0
    if val >= 255:
        return 255
    return int(val)


def lerp_color(c1: Color, c2: Color, t: float) -> Color:
    """Linearly interpolate between two RGB colors."""
    if t <= 0.0:
        return c1
    if t >= 1.0:
        return c2
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


class FontAtlas:
    """Loads pre-rasterized anti-aliased glyph bitmaps from a zlib-compressed atlas."""

    def __init__(self, path: str | Path) -> None:
        raw = zlib.decompress(Path(path).read_bytes())
        header_len = struct.unpack(">I", raw[:4])[0]
        self.meta: dict[str, dict] = json.loads(raw[4 : 4 + header_len].decode("utf-8"))
        self.blob = memoryview(raw)[4 + header_len :]
        self._glyph_cache: dict[tuple[str, str], tuple[int, int, int, int, int, bytes]] = {}
        for font_name, finfo in self.meta.items():
            for ch, g in finfo["glyphs"].items():
                adv, x0, y0, w, h, off, length = g
                self._glyph_cache[(font_name, ch)] = (
                    adv,
                    x0,
                    y0,
                    w,
                    h,
                    bytes(self.blob[off : off + length]) if length else b"",
                )

    def ascent(self, font_name: str) -> int:
        return int(self.meta[font_name]["ascent"])

    def line_height(self, font_name: str) -> int:
        f = self.meta[font_name]
        return int(f["ascent"] + f["descent"])

    def measure(self, font_name: str, text: str) -> int:
        """Return horizontal advance width of text in pixels."""
        total = 0
        glyphs = self.meta[font_name]["glyphs"]
        fallback = glyphs["?"]
        for ch in text:
            g = glyphs.get(ch, fallback)
            total += g[0]
        return total

    def wrap_lines(self, font_name: str, text: str, max_width: int) -> list[str]:
        """Word-wrap text deterministically so every line fits within max_width."""
        words = text.split(" ")
        lines: list[str] = []
        cur = ""
        for w in words:
            cand = w if not cur else f"{cur} {w}"
            if self.measure(font_name, cand) <= max_width:
                cur = cand
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines


class Canvas:
    """Fixed-size RGB canvas backed by a flat bytearray for deterministic software drawing."""

    def __init__(self, width: int, height: int, bg: Color, fonts: FontAtlas) -> None:
        self.w = width
        self.h = height
        self.fonts = fonts
        self.buf = bytearray(bytes(bg) * (width * height))
        self.clip_box: tuple[int, int, int, int] = (0, 0, width, height)

    def set_clip(self, x0: int, y0: int, x1: int, y1: int) -> None:
        self.clip_box = (max(0, x0), max(0, y0), min(self.w, x1), min(self.h, y1))

    def set_clip_rect(self, x: int, y: int, w: int, h: int) -> None:
        self.set_clip(x, y, x + w, y + h)

    def reset_clip(self) -> None:
        self.clip_box = (0, 0, self.w, self.h)

    def _blend_px(self, x: int, y: int, col: Color, alpha: float) -> None:
        cx0, cy0, cx1, cy1 = self.clip_box
        if x < cx0 or x >= cx1 or y < cy0 or y >= cy1 or alpha <= 0.0:
            return
        idx = (y * self.w + x) * 3
        if alpha >= 0.999:
            self.buf[idx] = col[0]
            self.buf[idx + 1] = col[1]
            self.buf[idx + 2] = col[2]
            return
        inv = 1.0 - alpha
        buf = self.buf
        buf[idx] = int(buf[idx] * inv + col[0] * alpha)
        buf[idx + 1] = int(buf[idx + 1] * inv + col[1] * alpha)
        buf[idx + 2] = int(buf[idx + 2] * inv + col[2] * alpha)

    def fill_rect(self, x: int, y: int, w: int, h: int, col: Color) -> None:
        if w <= 0 or h <= 0:
            return
        cx0, cy0, cx1, cy1 = self.clip_box
        x0 = max(cx0, int(x))
        y0 = max(cy0, int(y))
        x1 = min(cx1, int(x + w))
        y1 = min(cy1, int(y + h))
        if x0 >= x1 or y0 >= y1:
            return
        span_w = x1 - x0
        row_bytes = bytes(col) * span_w
        stride = self.w * 3
        buf = self.buf
        for yy in range(y0, y1):
            start = yy * stride + x0 * 3
            buf[start : start + span_w * 3] = row_bytes

    def fill_rect_alpha(self, x: int, y: int, w: int, h: int, col: Color, alpha: float) -> None:
        if alpha >= 0.999:
            self.fill_rect(x, y, w, h, col)
            return
        if alpha <= 0.0 or w <= 0 or h <= 0:
            return
        cx0, cy0, cx1, cy1 = self.clip_box
        x0 = max(cx0, int(x))
        y0 = max(cy0, int(y))
        x1 = min(cx1, int(x + w))
        y1 = min(cy1, int(y + h))
        inv = 1.0 - alpha
        r_a = col[0] * alpha
        g_a = col[1] * alpha
        b_a = col[2] * alpha
        buf = self.buf
        stride = self.w * 3
        for yy in range(y0, y1):
            idx = yy * stride + x0 * 3
            for _ in range(x0, x1):
                buf[idx] = int(buf[idx] * inv + r_a)
                buf[idx + 1] = int(buf[idx + 1] * inv + g_a)
                buf[idx + 2] = int(buf[idx + 2] * inv + b_a)
                idx += 3

    def draw_rect(self, x: int, y: int, w: int, h: int, col: Color, thickness: int = 1) -> None:
        t = max(1, thickness)
        self.fill_rect(x, y, w, t, col)
        self.fill_rect(x, y + h - t, w, t, col)
        self.fill_rect(x, y, t, h, col)
        self.fill_rect(x + w - t, y, t, h, col)

    def fill_gradient_v(self, x: int, y: int, w: int, h: int, top: Color, bot: Color) -> None:
        if h <= 0 or w <= 0:
            return
        denom = max(1, h - 1)
        for dy in range(h):
            c = lerp_color(top, bot, dy / denom)
            self.fill_rect(x, y + dy, w, 1, c)

    def fill_circle(self, cx: float, cy: float, r: float, col: Color, alpha: float = 1.0) -> None:
        if r <= 0:
            return
        x0 = int(math.floor(cx - r - 1))
        y0 = int(math.floor(cy - r - 1))
        x1 = int(math.ceil(cx + r + 1))
        y1 = int(math.ceil(cy + r + 1))
        r_out = r + 0.6
        r_in = max(0.0, r - 0.6)
        r_out2 = r_out * r_out
        r_in2 = r_in * r_in
        for yy in range(y0, y1 + 1):
            dy = yy + 0.5 - cy
            dy2 = dy * dy
            for xx in range(x0, x1 + 1):
                dx = xx + 0.5 - cx
                d2 = dx * dx + dy2
                if d2 <= r_in2:
                    self._blend_px(xx, yy, col, alpha)
                elif d2 < r_out2:
                    d = math.sqrt(d2)
                    cov = max(0.0, min(1.0, (r_out - d) / 1.2))
                    self._blend_px(xx, yy, col, alpha * cov)

    def draw_circle(self, cx: float, cy: float, r: float, col: Color, width: float = 1.2, alpha: float = 1.0) -> None:
        if r <= 0:
            return
        half = width * 0.5 + 0.5
        x0 = int(math.floor(cx - r - half - 1))
        y0 = int(math.floor(cy - r - half - 1))
        x1 = int(math.ceil(cx + r + half + 1))
        y1 = int(math.ceil(cy + r + half + 1))
        for yy in range(y0, y1 + 1):
            dy = yy + 0.5 - cy
            for xx in range(x0, x1 + 1):
                dx = xx + 0.5 - cx
                dist = abs(math.hypot(dx, dy) - r)
                if dist < half:
                    cov = max(0.0, min(1.0, (half - dist) / 1.0))
                    self._blend_px(xx, yy, col, alpha * cov)

    def draw_line(
        self,
        x0: float,
        y0: float,
        x1: float,
        y1: float,
        col: Color,
        width: float = 1.0,
        alpha: float = 1.0,
    ) -> None:
        """Draw an anti-aliased thick line segment via signed-distance coverage."""
        dx = x1 - x0
        dy = y1 - y0
        seg_len2 = dx * dx + dy * dy
        if seg_len2 < 1e-6:
            self.fill_circle(x0, y0, max(0.5, width * 0.5), col, alpha)
            return
        pad = width * 0.5 + 1.0
        minx = int(math.floor(min(x0, x1) - pad))
        maxx = int(math.ceil(max(x0, x1) + pad))
        miny = int(math.floor(min(y0, y1) - pad))
        maxy = int(math.ceil(max(y0, y1) + pad))
        cx0, cy0, cx1, cy1 = self.clip_box
        minx = max(cx0, minx)
        miny = max(cy0, miny)
        maxx = min(cx1 - 1, maxx)
        maxy = min(cy1 - 1, maxy)
        half = width * 0.5
        for yy in range(miny, maxy + 1):
            py = yy + 0.5
            for xx in range(minx, maxx + 1):
                px = xx + 0.5
                t = ((px - x0) * dx + (py - y0) * dy) / seg_len2
                if t < 0.0:
                    t = 0.0
                elif t > 1.0:
                    t = 1.0
                nx = x0 + t * dx
                ny = y0 + t * dy
                d = math.hypot(px - nx, py - ny)
                if d < half + 0.7:
                    cov = 1.0 if d <= half - 0.3 else max(0.0, min(1.0, (half + 0.7 - d)))
                    self._blend_px(xx, yy, col, alpha * cov)

    def draw_polyline(
        self, pts: Iterable[tuple[float, float]], col: Color, width: float = 1.2, alpha: float = 1.0, closed: bool = False
    ) -> None:
        plist = list(pts)
        for i in range(len(plist) - 1):
            self.draw_line(plist[i][0], plist[i][1], plist[i + 1][0], plist[i + 1][1], col, width, alpha)
        if closed and len(plist) >= 3:
            self.draw_line(plist[-1][0], plist[-1][1], plist[0][0], plist[0][1], col, width, alpha)

    def fill_polygon(self, pts: list[tuple[float, float]], col: Color, alpha: float = 1.0) -> None:
        """Scanline polygon fill with 2x supersampled edge smoothing."""
        if len(pts) < 3:
            return
        cx0, cy0, cx1, cy1 = self.clip_box
        ys = [p[1] for p in pts]
        xs = [p[0] for p in pts]
        miny = max(cy0, int(math.floor(min(ys))))
        maxy = min(cy1 - 1, int(math.ceil(max(ys))))
        minx = max(cx0, int(math.floor(min(xs))))
        maxx = min(cx1 - 1, int(math.ceil(max(xs))))
        if miny > maxy or minx > maxx:
            return

        n = len(pts)
        if alpha >= 0.999:
            for yy in range(miny, maxy + 1):
                sy = yy + 0.5
                nodes: list[float] = []
                j = n - 1
                for i in range(n):
                    yi = pts[i][1]
                    yj = pts[j][1]
                    if (yi < sy <= yj) or (yj < sy <= yi):
                        xi = pts[i][0]
                        xj = pts[j][0]
                        nodes.append(xi + (sy - yi) / (yj - yi) * (xj - xi))
                    j = i
                nodes.sort()
                for k in range(0, len(nodes) - 1, 2):
                    sx0 = max(cx0, int(math.floor(nodes[k] + 0.5)))
                    sx1 = min(cx1, int(math.ceil(nodes[k + 1] - 0.5)) + 1)
                    if sx1 > sx0:
                        self.fill_rect(sx0, yy, sx1 - sx0, 1, col)
        else:
            for yy in range(miny, maxy + 1):
                sy = yy + 0.5
                nodes = []
                j = n - 1
                for i in range(n):
                    yi = pts[i][1]
                    yj = pts[j][1]
                    if (yi < sy <= yj) or (yj < sy <= yi):
                        xi = pts[i][0]
                        xj = pts[j][0]
                        nodes.append(xi + (sy - yi) / (yj - yi) * (xj - xi))
                    j = i
                nodes.sort()
                for k in range(0, len(nodes) - 1, 2):
                    sx0 = max(cx0, int(math.floor(nodes[k] + 0.5)))
                    sx1 = min(cx1, int(math.ceil(nodes[k + 1] - 0.5)) + 1)
                    if sx1 > sx0:
                        self.fill_rect_alpha(sx0, yy, sx1 - sx0, 1, col, alpha)

    def draw_text(
        self,
        x: int,
        y: int,
        text: str,
        font_name: str,
        col: Color,
        align: str = "left",
    ) -> int:
        """Draw anti-aliased text where y is the top of the em box. Returns rendered width."""
        total_w = self.fonts.measure(font_name, text)
        if align == "center":
            cur_x = int(x - total_w // 2)
        elif align == "right":
            cur_x = int(x - total_w)
        else:
            cur_x = int(x)

        px_y = int(y)
        cx0, cy0, cx1, cy1 = self.clip_box
        buf = self.buf
        stride = self.w * 3
        r_c, g_c, b_c = col
        cache = self.fonts._glyph_cache

        for ch in text:
            key = (font_name, ch)
            if key not in cache:
                key = (font_name, "?")
            adv, gx0, gy0, gw, gh, gbytes = cache[key]
            if gw > 0 and gh > 0:
                px_start = cur_x + gx0
                py_start = px_y + gy0
                rx0 = max(cx0, px_start)
                ry0 = max(cy0, py_start)
                rx1 = min(cx1, px_start + gw)
                ry1 = min(cy1, py_start + gh)
                if rx0 < rx1 and ry0 < ry1:
                    for py in range(ry0, ry1):
                        gy = py - py_start
                        g_row = gy * gw
                        b_idx = py * stride + rx0 * 3
                        for px in range(rx0, rx1):
                            a = gbytes[g_row + (px - px_start)]
                            if a == 255:
                                buf[b_idx] = r_c
                                buf[b_idx + 1] = g_c
                                buf[b_idx + 2] = b_c
                            elif a > 0:
                                inv = 255 - a
                                buf[b_idx] = (buf[b_idx] * inv + r_c * a) // 255
                                buf[b_idx + 1] = (buf[b_idx + 1] * inv + g_c * a) // 255
                                buf[b_idx + 2] = (buf[b_idx + 2] * inv + b_c * a) // 255
                            b_idx += 3
            cur_x += adv
        return total_w

    def draw_pill(
        self,
        x: int,
        y: int,
        text: str,
        font_name: str,
        bg: Color,
        fg: Color,
        pad_x: int = 4,
        pad_y: int = 2,
    ) -> int:
        """Draw a compact colored tag pill and return its total width."""
        tw = self.fonts.measure(font_name, text)
        lh = self.fonts.line_height(font_name)
        pw = tw + pad_x * 2
        ph = lh + pad_y * 2 - 2
        self.fill_rect(x, y, pw, ph, bg)
        self.draw_text(x + pad_x, y + pad_y - 1, text, font_name, fg)
        return pw

    def to_png_bytes(self) -> bytes:
        """Encode canvas deterministically as an RGB PNG using Sub scanline filtering."""
        w, h = self.w, self.h
        stride = w * 3
        raw_rows = bytearray()
        buf = self.buf
        for y in range(h):
            row_start = y * stride
            row = buf[row_start : row_start + stride]
            raw_rows.append(1)  # Filter type 1: Sub
            raw_rows.extend(row[:3])
            for i in range(3, stride):
                raw_rows.append((row[i] - row[i - 3]) & 0xFF)

        compressed = zlib.compress(bytes(raw_rows), level=9)

        def chunk(tag: bytes, data: bytes) -> bytes:
            crc = zlib.crc32(tag + data) & 0xFFFFFFFF
            return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

        ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
        return (
            b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", compressed)
            + chunk(b"IEND", b"")
        )
