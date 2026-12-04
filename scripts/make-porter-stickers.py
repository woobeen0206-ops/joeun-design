"""Generate three editable Porter II cargo-gate sticker drafts.

Dimensions are conservative draft artwork sizes for a 2WD extra-long Super Cab.
Measure the actual flat panels, latches, ribs and seams before production.
"""

from pathlib import Path
from xml.sax.saxutils import escape


OUT = Path(__file__).resolve().parents[1] / "output" / "porter-3-sides"
OUT.mkdir(parents=True, exist_ok=True)

BRAND = "조은 디자인"
PHONE = "010 3200 8272"
SERVICE = "아파트 인테리어 · 상가 리모델링"
SLOGAN = "오랜 노하우와 새로운 감각이 만나는 곳"

PALETTES = {
    "navy": {
        "label": "1안 · 네이비 + 화이트 + 옐로",
        "bg": "#102A43", "main": "#FFFFFF", "accent": "#FFD43B", "sub": "#DCE4EA",
    },
    "charcoal": {
        "label": "2안 · 차콜 + 화이트 + 오렌지",
        "bg": "#171717", "main": "#FFFFFF", "accent": "#FFB000", "sub": "#D8D8D8",
    },
    "yellow": {
        "label": "3안 · 옐로 + 블랙",
        "bg": "#FFD400", "main": "#111111", "accent": "#111111", "sub": "#292929",
    },
}

NAVY_ACCENTS = {
    "coral": {
        "label": "A안 · 코랄",
        "bg": "#102A43", "main": "#FFFFFF", "accent": "#FF7A6B", "sub": "#DCE4EA",
    },
    "sky": {
        "label": "B안 · 하늘색",
        "bg": "#102A43", "main": "#FFFFFF", "accent": "#64D8FF", "sub": "#DCE4EA",
    },
    "mint": {
        "label": "C안 · 민트",
        "bg": "#102A43", "main": "#FFFFFF", "accent": "#72E0BE", "sub": "#DCE4EA",
    },
}

FINAL_PALETTE = {
    "label": "최종안 · 네이비 + 화이트",
    "bg": "#102A43", "main": "#FFFFFF", "accent": "#FFFFFF", "sub": "#DCE4EA",
}

BLUE_TRUCK_PALETTE = {
    "label": "파란 트럭용 · 아이보리 + 네이비",
    "bg": "#F7F5EF", "main": "#102A43", "accent": "#102A43", "sub": "#40566A",
}


def svg(width, height, face, palette=None):
    palette = palette or FINAL_PALETTE
    rear = face == "rear"
    canvas_width = 1000 if rear else 1500
    mark_x = 38 if rear else 48
    name_x = 128 if rear else 145
    name_y = 79
    name_size = 50 if rear else 58
    phone_size = 49 if rear else 62
    sub_y = 124
    phone_y = 72
    right_pad = 40 if rear else 52
    divider_x = 490 if rear else 735
    service_text = SERVICE
    service_size = 26 if face == "right" else (30 if rear else 29)
    if face == "right":
        divider_markup = (
            f'<line x1="620" y1="27" x2="620" y2="123" stroke="{palette["sub"]}" '
            f'stroke-width="1" opacity=".55"/>'
            f'<line x1="910" y1="27" x2="910" y2="123" stroke="{palette["sub"]}" '
            f'stroke-width="1" opacity=".55"/>'
        )
        middle_markup = (
            f'<text x="765" y="87" text-anchor="middle" fill="{palette["main"]}" '
            f'font-family="\'Apple SD Gothic Neo\', Arial, sans-serif" font-size="36" '
            f'font-weight="700">철거 · 원상복구</text>'
        )
    else:
        divider_markup = (
            f'<line x1="{divider_x}" y1="27" x2="{divider_x}" y2="123" '
            f'stroke="{palette["sub"]}" stroke-width="1" opacity=".55"/>'
        )
        middle_markup = ""
    slogan_markup = (
        f'<text x="{name_x}" y="{sub_y}" fill="{palette["sub"]}" '
        f'font-family="\'Apple SD Gothic Neo\', Arial, sans-serif" '
        f'font-size="{16 if rear else 22}" font-weight="600">{escape(SLOGAN)}</text>'
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" viewBox="0 0 {canvas_width} 150">
  <title>포터Ⅱ 적재함 {escape(face)} 스티커 시안 — {width} × {height} mm</title>
  <rect width="{canvas_width}" height="150" rx="5" fill="{palette['bg']}"/>
  <g transform="translate({mark_x} 36) scale(.88)" fill="none" stroke="{palette['main']}" stroke-width="6" stroke-linecap="butt" stroke-linejoin="miter">
    <path d="M3 30V3h27"/>
    <path d="M83 56v27H56"/>
    <path d="M47 21v23c0 7-4 10-10 10h-4" stroke-linejoin="round"/>
  </g>
  <circle cx="{mark_x+66}" cy="{36+8}" r="4.4" fill="{palette['accent']}"/>
  <text x="{name_x}" y="{name_y}" fill="{palette['main']}" font-family="'Apple SD Gothic Neo', Arial, sans-serif" font-size="{name_size}" font-weight="700" letter-spacing="-3">{escape(BRAND)}</text>
  {slogan_markup}
  {divider_markup}
  {middle_markup}
  <text x="{canvas_width-right_pad}" y="{phone_y}" text-anchor="end" fill="{palette['accent']}" font-family="Arial, sans-serif" font-size="{phone_size}" font-weight="700" letter-spacing="-1">{PHONE}</text>
  <text x="{canvas_width-right_pad}" y="124" text-anchor="end" fill="{palette['sub']}" font-family="'Apple SD Gothic Neo', Arial, sans-serif" font-size="{service_size}" font-weight="700">{escape(service_text)}</text>
</svg>
'''


# Enlarged production dimensions for Porter II Super Cab extra-long cargo gates.
for filename, width, height, face in [
    ("left.svg", 2100, 210, "left"),
    ("right.svg", 2100, 210, "right"),
    ("rear.svg", 1400, 210, "rear"),
]:
    (OUT / filename).write_text(svg(width, height, face), encoding="utf-8")

# Production-size artwork for every proposed color combination.
for palette_name, palette in PALETTES.items():
    for face, width in [("left", 2100), ("right", 2100), ("rear", 1400)]:
        (OUT / f"{face}-{palette_name}.svg").write_text(
            svg(width, 210, face, palette), encoding="utf-8"
        )

for accent_name, palette in NAVY_ACCENTS.items():
    for face, width in [("left", 2100), ("right", 2100), ("rear", 1400)]:
        (OUT / f"{face}-navy-{accent_name}.svg").write_text(
            svg(width, 210, face, palette), encoding="utf-8"
        )

for face, width in [("left", 2100), ("right", 2100), ("rear", 1400)]:
    (OUT / f"{face}-blue-truck.svg").write_text(
        svg(width, 210, face, BLUE_TRUCK_PALETTE), encoding="utf-8"
    )

preview = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="800" viewBox="0 0 1400 800">
<title>포터Ⅱ 초장축 슈퍼캡 적재함 3면 스티커 시안</title>
<rect width="1400" height="760" fill="#f3f1eb"/>
<text x="60" y="70" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="34" font-weight="700">포터Ⅱ 초장축 슈퍼캡 · 적재함 3면</text>
<text x="60" y="113" fill="#647268" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="18">확대 규격 · 좌우 2,100 × 210 mm   |   후면 1,400 × 210 mm</text>
<text x="60" y="168" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="20" font-weight="700">운전석 쪽</text>
<rect x="60" y="183" width="1300" height="161" rx="5" fill="#fff" stroke="#a9afab" stroke-width="2"/>
<svg x="233" y="216" width="954" height="95" viewBox="0 0 1500 150">{svg(2100,210,'left').split('>',1)[1].rsplit('</svg>',1)[0]}</svg>
<text x="60" y="361" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="20" font-weight="700">조수석 쪽</text>
<rect x="60" y="376" width="1300" height="161" rx="5" fill="#fff" stroke="#a9afab" stroke-width="2"/>
<svg x="233" y="409" width="954" height="95" viewBox="0 0 1500 150">{svg(2100,210,'right').split('>',1)[1].rsplit('</svg>',1)[0]}</svg>
<text x="60" y="554" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="20" font-weight="700">뒤쪽 문</text>
<rect x="60" y="569" width="815" height="161" rx="5" fill="#fff" stroke="#a9afab" stroke-width="2"/>
<svg x="118" y="602" width="700" height="95" viewBox="0 0 1000 150">{svg(1400,210,'rear').split('>',1)[1].rsplit('</svg>',1)[0]}</svg>
<text x="60" y="775" fill="#647268" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="16">시안 크기입니다. 실제 평평한 부착 면, 잠금쇠, 굴곡 위치를 실측한 뒤 인쇄하세요.</text>
</svg>'''
(OUT / "preview.svg").write_text(preview, encoding="utf-8")

blue_preview = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="800" viewBox="0 0 1400 800">
<title>파란 포터Ⅱ용 적재함 3면 스티커 시안</title>
<rect width="1400" height="800" fill="#f3f1eb"/>
<text x="60" y="70" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="34" font-weight="700">파란 포터Ⅱ용 · 밝은 바탕 반전 시안</text>
<text x="60" y="113" fill="#647268" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="18">아이보리 바탕 + 네이비 글자 · 좌우 2,100 × 210 mm | 후면 1,400 × 210 mm</text>
<text x="60" y="168" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="20" font-weight="700">운전석 쪽</text>
<rect x="60" y="183" width="1300" height="161" rx="5" fill="#2F6FA3" stroke="#24587F" stroke-width="2"/>
<svg x="233" y="216" width="954" height="95" viewBox="0 0 1500 150">{svg(2100,210,'left',BLUE_TRUCK_PALETTE).split('>',1)[1].rsplit('</svg>',1)[0]}</svg>
<text x="60" y="361" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="20" font-weight="700">조수석 쪽</text>
<rect x="60" y="376" width="1300" height="161" rx="5" fill="#2F6FA3" stroke="#24587F" stroke-width="2"/>
<svg x="233" y="409" width="954" height="95" viewBox="0 0 1500 150">{svg(2100,210,'right',BLUE_TRUCK_PALETTE).split('>',1)[1].rsplit('</svg>',1)[0]}</svg>
<text x="60" y="554" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="20" font-weight="700">뒤쪽 문</text>
<rect x="60" y="569" width="815" height="161" rx="5" fill="#2F6FA3" stroke="#24587F" stroke-width="2"/>
<svg x="118" y="602" width="700" height="95" viewBox="0 0 1000 150">{svg(1400,210,'rear',BLUE_TRUCK_PALETTE).split('>',1)[1].rsplit('</svg>',1)[0]}</svg>
<text x="60" y="775" fill="#647268" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="16">차량 파란색은 예시입니다. 실제 차량색과 아이보리 시트 견본을 함께 보고 최종 선택하세요.</text>
</svg>'''
(OUT / "blue-truck-preview.svg").write_text(blue_preview, encoding="utf-8")

passenger_white = svg(2100, 210, "right").split(">", 1)[1].rsplit("</svg>", 1)[0]
passenger_blue = svg(2100, 210, "right", BLUE_TRUCK_PALETTE).split(">", 1)[1].rsplit("</svg>", 1)[0]
passenger_preview = f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="500" viewBox="0 0 800 500">
<title>조수석 중앙 공간 활용 비교 시안</title>
<rect width="800" height="500" fill="#f3f1eb"/>
<text x="50" y="52" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="26" font-weight="700">조수석 쪽 · 중앙 공간 활용</text>
<text x="50" y="91" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="17" font-weight="700">흰색 트럭용</text>
<rect x="50" y="108" width="700" height="120" rx="5" fill="#fff" stroke="#a9afab"/>
<svg x="50" y="133" width="700" height="70" viewBox="0 0 1500 150">{passenger_white}</svg>
<text x="50" y="278" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="17" font-weight="700">파란색 트럭용</text>
<rect x="50" y="295" width="700" height="120" rx="5" fill="#2F6FA3" stroke="#24587F"/>
<svg x="50" y="320" width="700" height="70" viewBox="0 0 1500 150">{passenger_blue}</svg>
<text x="50" y="462" fill="#647268" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="15">중앙에 철거 · 원상복구를 독립 배치하고, 오른쪽에는 전화번호와 업종을 유지했습니다.</text>
</svg>'''
(OUT / "passenger-side-preview.svg").write_text(passenger_preview, encoding="utf-8")

rows = []
for index, palette in enumerate(PALETTES.values()):
    y = 145 + index * 205
    art = svg(1500, 150, "left", palette).split(">", 1)[1].rsplit("</svg>", 1)[0]
    rows.append(f'''
  <text x="70" y="{y-22}" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="23" font-weight="700">{palette['label']}</text>
  <rect x="70" y="{y}" width="1260" height="151" rx="7" fill="#ffffff" stroke="#b5bbb7" stroke-width="2"/>
  <svg x="325" y="{y+38}" width="750" height="75" viewBox="0 0 1500 150">{art}</svg>''')

color_preview = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="800" viewBox="0 0 1400 800">
  <title>조은 디자인 포터 스티커 색상 비교</title>
  <rect width="1400" height="800" fill="#f3f1eb"/>
  <text x="70" y="66" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="34" font-weight="700">포터Ⅱ 스티커 색상 비교</text>
  <text x="70" y="103" fill="#647268" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="18">옆면 2,100 × 210 mm를 흰색 적재함 중앙에 배치한 모습</text>
  {''.join(rows)}
  <text x="70" y="775" fill="#647268" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="17">추천: 1안 — 고급스러운 인상과 도로 가독성의 균형이 가장 좋습니다.</text>
</svg>'''
(OUT / "color-options.svg").write_text(color_preview, encoding="utf-8")

accent_rows = []
for index, palette in enumerate(NAVY_ACCENTS.values()):
    y = 145 + index * 205
    art = svg(1500, 150, "left", palette).split(">", 1)[1].rsplit("</svg>", 1)[0]
    accent_rows.append(f'''
  <text x="70" y="{y-22}" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="23" font-weight="700">{palette['label']}</text>
  <rect x="70" y="{y}" width="1260" height="151" rx="7" fill="#ffffff" stroke="#b5bbb7" stroke-width="2"/>
  <svg x="325" y="{y+38}" width="750" height="75" viewBox="0 0 1500 150">{art}</svg>''')

accent_preview = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="800" viewBox="0 0 1400 800">
  <title>네이비 포터 스티커 강조색 비교</title>
  <rect width="1400" height="800" fill="#f3f1eb"/>
  <text x="70" y="66" fill="#263e32" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="34" font-weight="700">네이비 시안 · 강조색 비교</text>
  <text x="70" y="103" fill="#647268" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="18">전화번호와 로고 포인트 색상만 변경했습니다.</text>
  {''.join(accent_rows)}
  <text x="70" y="775" fill="#647268" font-family="'Apple SD Gothic Neo',Arial,sans-serif" font-size="17">추천: A안 코랄 — 눈에 잘 띄면서 인테리어 브랜드의 따뜻한 인상을 줍니다.</text>
</svg>'''
(OUT / "navy-accent-options.svg").write_text(accent_preview, encoding="utf-8")
