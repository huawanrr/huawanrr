"""Generate light/dark SVG banner and project cards for huawanrr GitHub profile."""

from __future__ import annotations

import html
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT_SANS = (
    "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', "
    "'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"
)
FONT_MONO = "ui-monospace, 'SF Mono', 'Cascadia Code', Menlo, Consolas, monospace"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "border": "#30363d",
        "fg": "#e6edf3",
        "fg2": "#9198a1",
        "fg3": "#6e7681",
        "dot": "#e6edf3",
        "dot_alpha": 0.18,
        "accent": "#ff5a36",
    },
    "light": {
        "bg": "#ffffff",
        "border": "#d0d7de",
        "fg": "#1f2328",
        "fg2": "#59636e",
        "fg3": "#818b98",
        "dot": "#1f2328",
        "dot_alpha": 0.20,
        "accent": "#e5431d",
    },
}

LANG_COLORS = {
    "Python": "#3572A5",
    "C++": "#f34b7d",
    "CSS": "#563d7c",
    "Jupyter Notebook": "#DA5B0B",
    "HTML": "#e34c26",
}

PROJECTS = [
    {
        "no": "01",
        "repo": "MetaX-InferLab",
        "desc": "4×MetaX C500 上的 Gemma 4 推理实验、复现脚本与实测记录",
        "lang": "Python",
    },
    {
        "no": "02",
        "repo": "nano-vllm101",
        "desc": "从零实现的轻量 vLLM 推理引擎，含前缀缓存与张量并行",
        "lang": "Python",
    },
    {
        "no": "03",
        "repo": "multi-paradigm-operator",
        "desc": "多范式 GPU 算子开发实战书稿（MACA C++ / TileLang / 九齿）",
        "lang": None,
    },
    {
        "no": "04",
        "repo": "huawanrr.github.io",
        "desc": "个人网站与技术笔记，Hugo 自写主题",
        "lang": "CSS",
    },
]


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def char_width(ch: str) -> int:
    code = ord(ch)
    if (
        0x2E80 <= code <= 0x9FFF
        or 0xF900 <= code <= 0xFAFF
        or 0xFE10 <= code <= 0xFE6F
        or 0xFF00 <= code <= 0xFF60
        or 0x20000 <= code <= 0x2FA1F
        or ch in "×—·，。、；：（）《》「」"
    ):
        return 2
    return 1


def wrap_lines(text: str, max_units: int = 58, max_lines: int = 2) -> list[str]:
    """Wrap text into at most `max_lines` lines by display width."""
    lines: list[str] = []
    cur = ""
    cur_w = 0
    idx = 0
    n = len(text)

    while idx < n:
        ch = text[idx]
        w = char_width(ch)
        if cur_w + w <= max_units:
            cur += ch
            cur_w += w
            idx += 1
            continue

        # Prefer breaking at an ASCII space if near the end of an English word.
        if ch != " " and " " in cur:
            sp = cur.rfind(" ")
            tail_w = sum(char_width(c) for c in cur[sp + 1 :])
            if tail_w <= 14:
                lines.append(cur[:sp].rstrip())
                cur = cur[sp + 1 :].lstrip()
                cur_w = sum(char_width(c) for c in cur)
                if len(lines) == max_lines:
                    break
                continue

        lines.append(cur.rstrip())
        cur = ch if ch != " " else ""
        cur_w = char_width(cur) if cur else 0
        idx += 1
        if len(lines) == max_lines:
            break

    if cur and len(lines) < max_lines:
        lines.append(cur.rstrip())
    elif idx < n and len(lines) == max_lines:
        last = lines[-1]
        while last and sum(char_width(c) for c in last) > max_units - 2:
            last = last[:-1]
        lines[-1] = last.rstrip() + "…"

    return lines[:max_lines]


def render_header(theme_name: str, c: dict) -> str:
    cx, cy = 880, 170
    gap = 22
    base_dots: list[str] = []
    hot_dots: list[str] = []

    for y in range(18, 326, gap):
        for x in range(474, 1184, gap):
            d = math.hypot(x - cx, y - cy)
            if d < 69:
                opacity = max(0.22, min(0.95, 0.95 * ((1 - d / 72) ** 1.1)))
                hot_dots.append(
                    f'<rect x="{x - 1.4}" y="{y - 1.4}" width="2.8" height="2.8" '
                    f'fill="{c["accent"]}" fill-opacity="{opacity:.2f}"/>'
                )
            else:
                base_dots.append(f'<rect x="{x - 1.1}" y="{y - 1.1}" width="2.2" height="2.2"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 340" width="1200" height="340" role="img" aria-label="huawan">
  <defs>
    <radialGradient id="dotMaskGrad-{theme_name}" cx="73.3%" cy="50%" r="36%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="1"/>
      <stop offset="55%" stop-color="#ffffff" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <mask id="dotMask-{theme_name}">
      <rect x="440" y="0" width="760" height="340" fill="url(#dotMaskGrad-{theme_name})"/>
    </mask>
  </defs>
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .breathe {{ animation: breathe 4s ease-in-out infinite; }}
    @keyframes breathe {{
      0%, 100% {{ opacity: 0.55; }}
      50% {{ opacity: 1; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .breathe {{ animation: none; opacity: 0.9; }}
    }}
  </style>

  <rect x="0.5" y="0.5" width="1199" height="339" rx="15.5" fill="{c['bg']}" stroke="{c['border']}"/>

  <g mask="url(#dotMask-{theme_name})">
    <g fill="{c['dot']}" fill-opacity="{c['dot_alpha']}">
      {"".join(base_dots)}
    </g>
    <g class="breathe">
      {"".join(hot_dots)}
    </g>
  </g>

  <rect x="64" y="87" width="28" height="2" fill="{c['accent']}"/>
  <text x="104" y="92" class="mono" font-size="13" letter-spacing="3" fill="{c['fg2']}">HELLO, I&apos;M</text>

  <text x="64" y="192" class="sans" font-size="104" font-weight="700" letter-spacing="-4" fill="{c['fg']}">huawan<tspan fill="{c['accent']}" letter-spacing="0">.</tspan></text>

  <text x="64" y="242" class="sans" font-size="22" font-weight="400" fill="{c['fg2']}">AI 系统 · LLM 推理 · 算子与调度</text>

  <circle cx="68" cy="287" r="4" fill="{c['accent']}" class="breathe"/>
  <text x="82" y="292" xml:space="preserve" class="mono" font-size="13" fill="{c['fg3']}">Jinan, China  ·  SDUFE  ·  huawanrr.github.io</text>
</svg>
"""


def render_card(proj: dict, c: dict) -> str:
    lines = wrap_lines(proj["desc"], max_units=58, max_lines=2)
    line_svg = "\n  ".join(
        f'<text x="28" y="{88 + i * 24}" class="sans" font-size="15" fill="{c["fg2"]}">{esc(line)}</text>'
        for i, line in enumerate(lines)
    )

    lang = proj["lang"]
    if lang:
        dot_color = LANG_COLORS.get(lang, c["fg3"])
        lang_svg = (
            f'<circle cx="33" cy="136" r="5" fill="{dot_color}"/>\n  '
            f'<text x="46" y="140" class="mono" font-size="12" fill="{c["fg2"]}">{esc(lang)}</text>'
        )
    else:
        lang_svg = f'<text x="28" y="140" class="mono" font-size="12" fill="{c["fg3"]}">—</text>'

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 168" width="600" height="168" role="img" aria-label="{esc(proj['repo'])}">
  <style>
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>
  <rect x="0.5" y="0.5" width="599" height="167" rx="11.5" fill="{c['bg']}" stroke="{c['border']}"/>
  <text x="28" y="46" class="mono" font-size="12" fill="{c['fg3']}">{proj['no']}</text>
  <text x="64" y="46" class="sans" font-size="22" font-weight="600" letter-spacing="-0.3" fill="{c['fg']}">{esc(proj['repo'])}</text>
  {line_svg}
  {lang_svg}
  <text x="572" y="140" text-anchor="end" class="mono" font-size="16" fill="{c['accent']}">↗</text>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme_name, palette in THEMES.items():
        (ASSETS / f"header-{theme_name}.svg").write_text(
            render_header(theme_name, palette), encoding="utf-8", newline="\n"
        )
        for proj in PROJECTS:
            (ASSETS / f"card-{proj['repo']}-{theme_name}.svg").write_text(
                render_card(proj, palette), encoding="utf-8", newline="\n"
            )
    print(f"Generated {len(list(ASSETS.glob('*.svg')))} SVG files in {ASSETS}")


if __name__ == "__main__":
    main()
