"""BARAM-DAC 블록도 생성기.

    python3 docs/images/gen_images.py

block-board.svg(보드 블록도: 부품과 연결, 전원 트리), block-function.svg(기능 블록도: 신호, 클럭, 제어, 전원의 흐름)를 만든다.
회로도의 넷을 고치면 이 그림도 함께 고친다. 핀 이름은 tools/easyeda/build/netlist.json, docs/handoff/pinmap.md 와 같다.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "Helvetica, Arial, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif"
D, A, K, W_, G, M = (("#2f6fd6", "#f5f8fe"), ("#2e9e5b", "#f3fbf6"), ("#b8860b", "#fffaf0"), ("#d64545", "#fef5f5"), ("#777", "#f7f7f7"), ("#7a4fc9", "#f8f5fd"))
COL = {"g": "#666", "d": D[0], "a": A[0], "k": K[0], "w": W_[0], "m": M[0]}   # 회색 제어, 파랑 디지털, 초록 아날로그, 노랑 클럭, 빨강 전원, 보라 펌웨어
BOARD, EDGE = "#3563ae", "#1f3f75"
parts = []
add = parts.append


def text(x, y, s, size=14, weight="normal", anchor="start", fill="#222"):
    add(f'<text x="{x:g}" y="{y:g}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{s}</text>')


def rect(x, y, w, h, fill, stroke="none", rx=0, sw=1, extra=""):
    add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')


def path(pts, color="#666", sw=1.8, extra=""):
    add('<path d="M' + "L".join(f"{x:g} {y:g}" for x, y in pts) + f'" stroke="{color}" stroke-width="{sw}" fill="none"{extra}/>')


def begin(w, h, title):
    parts.clear()
    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t"><title id="t">{title}</title>')
    rect(0, 0, w, h, "#fff")
    add("<defs>" + "".join(f'<marker id="{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                           f'<path d="M0 0L10 5L0 10z" fill="{v}"/></marker>' for k, v in COL.items()) + "</defs>")


def save(name):
    add("</svg>")
    open(os.path.join(HERE, name), "w", encoding="utf-8").write("\n".join(parts) + "\n")
    print("ok", name)


def box(x, y, w, h, t, sub="", c=D, dash=False):
    """가운데 정렬 상자. sub 는 문자열이나 줄 목록"""
    rect(x, y, w, h, c[1], c[0], 8, 1.8, ' stroke-dasharray="6 4"' if dash else "")
    subs = [sub] if isinstance(sub, str) and sub else list(sub or [])
    y0 = y + h / 2 + 5 - 9 * len(subs)
    text(x + w / 2, y0, t, 15, "bold", "middle")
    for i, s in enumerate(subs):
        text(x + w / 2, y0 + 19 + 17 * i, s, 12.5, "normal", "middle", "#555")


def wire(pts, k="g", both=False, label=None, at=None, anchor="middle"):
    path(pts, COL[k], 1.8, (f' marker-start="url(#{k})"' if both else "") + f' marker-end="url(#{k})"')
    if label:
        x, y = at or ((pts[0][0] + pts[1][0]) / 2, pts[0][1] - 7)
        text(x, y, label, 12, "normal", anchor, "#444")


def legend(x, y, items):
    for k, s in items:
        path([(x, y), (x + 26, y)], COL[k], 3)
        text(x + 33, y + 5, s, 13, fill="#444")
        x += 33 + len(s) * 11.5 + 26


def board():
    W, H = 1400, 1090
    begin(W, H, "BARAM-DAC R1.0 보드 블록도")
    text(40, 50, "BARAM-DAC R1.0 — 보드 블록도", 26, "bold")
    legend(800, 45, (("d", "디지털"), ("a", "아날로그"), ("k", "클럭"), ("g", "제어"), ("w", "전원")))
    MX, MW, MY, MH = 460, 270, 90, 590
    rect(MX, MY, MW, MH, BOARD, EDGE, 14, 2)
    text(MX + MW / 2, MY + MH - 60, "AT32F405RCT7-7", 22, "bold", "middle", "#fff")
    text(MX + MW / 2, MY + MH - 37, "Cortex-M4F 216 MHz · LQFP64", 13, "normal", "middle", "#dfe8f7")
    text(MX + MW / 2, MY + MH - 17, "플래시 256 KB · SRAM 102 KB", 13, "normal", "middle", "#dfe8f7")
    bh, st = 56, 72
    # 왼쪽: 외부 연결과 조작부
    left = [(("USB-C (CN1)", "USB 2.0 High-Speed · 5 V"), ("USBLC6-2SC6", "ESD"), "OTGHS1", D, "d", 2),
            (("디버그 (CN2)", "SWD · UART · 1.25 mm 6핀"), None, "SWD · USART1", D, "d", 2),
            (("LCD 1.14\" (CN3)", "ST7789 135 × 240"), ("33 Ω · 백라이트", "PWM → DC (PNP)"), "SPI1 · TMR1", D, "d", 0),
            (("버튼 4개", "VOL- · VOL+ · EQ · MUTE"), None, "GPIO · TMR2", G, "g", 1),
            (("상태 LED", ""), None, "PC12", G, "g", 0),
            (("크리스털 (X1)", "12 MHz"), None, "HEXT", K, "k", 1),
            (("QSPI 플래시 (U13)", "16 MB"), None, "QSPI1", G, "g", 2)]
    for i, (a, b, port, c, k, way) in enumerate(left):
        y = MY + 12 + i * st
        m = y + bh / 2
        box(40, y, 205, bh, *a, c, dash="선택" in a[1])
        segs = [(247, 283), (422, MX - 3)] if b else [(247, MX - 3)]
        if b:
            box(285, y, 135, bh, *b, c)
        for x1, x2 in segs:
            wire([(x2, m), (x1, m)] if way == 0 else [(x1, m), (x2, m)], k, way == 2)
        text(MX + 12, m + 5, port, 13, "bold", "start", "#fff")
    # 오른쪽: 오디오
    R, CX, CW, SX, SW = MX + MW, 1080, 280, 820, 170
    box(CX, MY + 12, CW, 206, "CS43198 (U2)", ("DAC · I2S 마스터", "내부 볼륨 · 130 dB(A)"), A)
    y = [MY + 12 + i * st for i in range(8)]
    for i, (t, s, port, c, k, both) in enumerate((("PCA9306 (U11)", "I2C 3.3 ↔ 1.8 V", "I2C3", D, "d", True), ("74AVC4T245 (U10)", "I2S · RESET 3.3 ↔ 1.8 V", "I2SF5 · PB8", D, "d", True),
                                                  ("오실레이터 (X2 · X3)", "24.576 / 22.5792 MHz", "PC2 · PC3", K, "k", False))):
        m = y[i] + bh / 2
        box(SX, y[i], SW, bh, t, s, c)
        wire([(R + 3, m), (SX - 3, m)], "g" if i == 2 else k, both, "EN" if i == 2 else None)
        wire([(SX + SW + 3, m), (CX - 3, m)], k, both, ("SCL · SDA", "BCLK · LRCK · DATA", "MCLK")[i] if i != 1 else "I2S", None)
        text(R - 12, m + 5, port, 13, "bold", "end", "#fff")
    ya, yr, yj = MY + 264, MY + 368, MY + 472
    box(CX, ya, CW, 64, "OPA1622 (U3)", "차동 → 단일, 이득 1 · 1 kΩ 0.1 % · C0G", A)
    box(CX, yr, CW, 64, "뮤트 릴레이 G6K-2F-Y (K1)", "꺼지면 헤드폰을 GND 로", A)
    box(CX, yj, CW, 64, "3.5 mm 잭 (CN4)", "이어폰 · 헤드폰 · ESD (D4, D5)", A)
    mx = CX + CW / 2
    wire([(mx, MY + 220), (mx, ya - 3)], "a", label="OUT L/R · REF", at=(mx + 10, MY + 246), anchor="start")
    wire([(mx, ya + 66), (mx, yr - 3)], "a", label="AMP_L/R", at=(mx + 10, ya + 89), anchor="start")
    wire([(mx, yr + 66), (mx, yj - 3)], "a", label="HP_L/R", at=(mx + 10, yr + 89), anchor="start")
    wire([(R + 3, ya + 32), (CX - 3, ya + 32)], "g", label="AMP_EN")
    text(R - 12, ya + 37, "PA2", 13, "bold", "end", "#fff")
    box(SX, yr + 4, SW, bh, "릴레이 구동 (Q3)", "NPN · 역기전력 다이오드", G)
    wire([(R + 3, yr + 32), (SX - 3, yr + 32)], "g", label="MUTE", at=(R + 44, yr + 25))
    wire([(SX + SW + 3, yr + 32), (CX - 3, yr + 32)])
    text(R - 12, yr + 37, "PA0", 13, "bold", "end", "#fff")
    box(SX, yj + 4, SW, bh, "±5 V 전원 켜기", "TPS65131 · LDO 의 EN", W_)
    wire([(R + 3, yj + 32), (SX - 3, yj + 32)], "g", label="PWR", at=(R + 44, yj + 25))
    text(R - 12, yj + 37, "PA1", 13, "bold", "end", "#fff")
    # 전원 트리
    PY = 706
    rect(24, PY, W - 48, 360, "#fffdfd", "#e3b5b5", 10)
    text(40, PY + 28, "전원", 16, "bold", fill=W_[0])
    box(40, PY + 150, 110, 60, "VBUS", "퓨즈(F1) 뒤 5 V", W_)
    BX = 178
    rows = [(PY + 40, [(150, "LP5907-3.3 (U7)", "3.3 V LDO"), (110, "+3V3", ""), (400, "MCU · 레벨 변환 3.3 V 쪽 · 플래시", "페라이트 비드 → VDDA, 페라이트 비드 → LCD")]),
            (PY + 120, [(150, "TPS7A2036 (U8)", "3.6 V 저잡음 LDO"), (110, "+3V6", "DAC VP"), (150, "LP5907-1.8 (U9)", "1.8 V LDO"), (110, "+1V8", ""), (400, "DAC 디지털 · 오실레이터 · 레벨 변환", "페라이트 비드 → +1V8A (DAC 아날로그)")]),
            (PY + 200, [(130, "AO3401A (Q1)", "꺼지면 완전 차단"), (150, "TPS65131 (U4)", "±6.5 V · 1.38 MHz"), (150, "LC 필터", "4.7 µH + 47 µF"), (190, "TPS7A4901 / A3001", "저잡음 LDO (U5 · U6)"), (110, "±5VA", "+4.93 / -4.9 V"), (150, "OPA1622", "앰프")]),
            (PY + 280, [(260, "릴레이 코일 · LCD 백라이트", "VBUS 5 V 를 직접 사용")])]
    path([(152, PY + 180), (BX, PY + 180)], W_[0])
    path([(BX, rows[0][0] + 30), (BX, rows[-1][0] + 30)], W_[0])
    for yy, ch in rows:
        x = BX + 40
        wire([(BX, yy + 30), (x - 3, yy + 30)], "w")
        for i, (w, t, s) in enumerate(ch):
            w = max(w, 290) if "코일" in t else w
            box(x, yy, w, 60, t, s, W_)
            if i < len(ch) - 1:
                wire([(x + w + 2, yy + 30), (x + w + 35, yy + 30)], "w")
            x += w + 38
    save("block-board.svg")


def function():
    W, H = 1400, 1130
    begin(W, H, "BARAM-DAC R1.0 기능 블록도")
    text(40, 50, "BARAM-DAC R1.0 — 기능 블록도", 26, "bold")
    legend(800, 45, (("m", "펌웨어"), ("d", "디지털"), ("a", "아날로그"), ("k", "클럭"), ("w", "전원")))

    def lane(y, h, name, c):
        rect(24, y, W - 48, h, "#fff", "#d5d5d5", 10)
        text(40, y + 26, name, 16, "bold", fill=c[0])
    # 1. 신호
    y = 76
    lane(y, 300, "1. 오디오 신호", A)
    rect(212, y + 44, 598, 150, "none", M[0], 10, 1.2, ' stroke-dasharray="5 4"')
    text(224, y + 62, "MCU 펌웨어", 13, "bold", fill=M[0])
    yy, bh = y + 78, 90
    chain = [(40, 140, "PC · 휴대폰", ("USB 호스트",), G), (226, 150, "USB 수신", ("UAC2 비동기", "ISR"), M), (418, 110, "링 버퍼", ("SRAM",), M), (570, 110, "EQ", ("오디오 태스크",), M), (722, 76, "I2S", ("DMA",), M),
             (850, 130, "레벨 변환", ("3.3 → 1.8 V",), D), (1020, 150, "DAC", ("CS43198", "디지털 볼륨"), A)]
    for i, (x, w, t, s, c) in enumerate(chain):
        box(x, yy, w, bh, t, s, c)
        if i:
            px = chain[i - 1][0] + chain[i - 1][1]
            wire([(px + 2, yy + bh / 2), (x - 3, yy + bh / 2)], "m" if 2 <= i <= 4 else "d")
    wire([(473, yy + bh + 2), (473, y + 226), (110, y + 226), (110, yy + bh + 3)], "d", label="명시적 피드백: 버퍼 잔량으로 호스트의 전송량을 맞춘다", at=(292, y + 219))
    ax = [(1210, yy, 150, bh, "차동 → 단일", ("OPA1622", "이득 1, 최대 2 Vrms"))]
    box(*ax[0][:4], ax[0][4], ax[0][5], A)
    wire([(1172, yy + bh / 2), (1207, yy + bh / 2)], "a")
    box(1020, y + 216, 150, 64, "뮤트 릴레이", "켜고 끌 때 팝 차단", A)
    box(780, y + 216, 180, 64, "3.5 mm 잭", "이어폰 · 헤드폰", A)
    wire([(1285, yy + bh + 2), (1285, y + 248), (1173, y + 248)], "a")
    wire([(1018, y + 248), (963, y + 248)], "a")
    # 2. 클럭
    y = 392
    lane(y, 160, "2. 클럭 — DAC 가 마스터, MCU 는 따라간다", K)
    box(40, y + 46, 220, 40, "24.576 MHz (48 kHz 계열)", "", K)
    box(40, y + 98, 220, 40, "22.5792 MHz (44.1 kHz 계열)", "", K)
    box(330, y + 62, 200, 60, "CS43198", "MCLK → BCLK · LRCK 생성", A)
    path([(262, y + 66), (290, y + 66), (290, y + 92)], K[0])
    path([(262, y + 118), (290, y + 118), (290, y + 92)], K[0])
    wire([(290, y + 92), (327, y + 92)], "k")
    text(300, y + 50, "펌웨어가 하나만 켠다", 12, fill="#444")
    box(650, y + 62, 150, 60, "레벨 변환", "1.8 → 3.3 V", D)
    box(860, y + 62, 190, 60, "MCU I2S 슬레이브 송신", "I2SF5 + DMA", M)
    wire([(532, y + 92), (647, y + 92)], "k", label="BCLK · LRCK")
    wire([(802, y + 92), (857, y + 92)], "k")
    box(1130, y + 62, 230, 60, "12 MHz 크리스털", "CPU · USB 전용, 음질과 무관", G)
    # 3. 제어
    y = 568
    lane(y, 250, "3. 제어 — FreeRTOS", M)
    rect(40, y + 42, 1320, 62, "#fdf6ec", "#d9a441", 8, 1.4)
    text(56, y + 68, "인터럽트 · DMA — 모든 태스크보다 먼저 실행 (RTOS 함수를 부를 수 있는 가장 높은 우선순위)", 14, "bold")
    text(56, y + 90, "USB HS 수신 · 피드백 · I2S DMA 반/전체 완료. 화면이나 버튼 처리가 늦어도 소리는 끊기지 않는다", 13, fill="#444")
    tasks = [("USB 태스크", ("TinyUSB 처리", "설정 · 음량 요청", "우선순위 최상")), ("오디오 태스크", ("EQ 계산 · 프리셋 전환", "샘플레이트 변경", "우선순위 상")), ("시스템 태스크", ("전원·DAC·앰프·릴레이 순서", "음소거 · 음량 제한", "우선순위 중")),
             ("버튼 태스크", ("짧게 / 길게 / 연속", "5 ms 주기", "우선순위 중")), ("LCD 태스크", ("바뀐 부분만 그리기", "무음이면 멈춤", "우선순위 하")), ("CLI 태스크", ("UART 진단 · 로그", "", "우선순위 하"))]
    w = 200
    for i, (t, s) in enumerate(tasks):
        x = 40 + i * (w + 24)
        box(x, y + 128, w, 100, t, [q for q in s if q], M)
        path([(x + w / 2, y + 104), (x + w / 2, y + 128)], "#bbb", 1.4)
    # 4. 전원
    y = 834
    lane(y, 272, "4. 전원 — 잡음을 단계로 거른다", W_)
    box(40, y + 118, 120, 60, "USB 5 V", "", W_)
    path([(162, y + 148), (190, y + 148)], W_[0])
    path([(190, y + 72), (190, y + 224)], W_[0])
    rows = [(y + 42, [(190, "저잡음 LDO 3.3 V", "디지털 전용"), (300, "MCU · LCD · 버튼", "디지털 전류는 보드 왼쪽에서만 순환")]),
            (y + 118, [(190, "저잡음 LDO 3.6 V", "DAC 출력단"), (190, "저잡음 LDO 1.8 V", "3.6 V 에서 받아 순서 보장"), (300, "DAC · 오실레이터", "3.6 V 가 먼저 켜지고 나중에 꺼짐")]),
            (y + 194, [(190, "전환 전원 ±6.5 V", "1.38 MHz 고정"), (190, "LC 필터", "차단 약 10.7 kHz"), (190, "저잡음 LDO ±5 V", "남은 리플 제거"), (300, "앰프 OPA1622", "PWR_EN 으로 음소거 뒤에 켠다")])]
    for yy, ch in rows:
        x = 230
        wire([(190, yy + 30), (x - 3, yy + 30)], "w")
        for i, (w, t, s) in enumerate(ch):
            box(x, yy, w, 60, t, s, W_)
            if i < len(ch) - 1:
                wire([(x + w + 2, yy + 30), (x + w + 41, yy + 30)], "w")
            x += w + 44
    save("block-function.svg")


if __name__ == "__main__":
    board()
    function()
