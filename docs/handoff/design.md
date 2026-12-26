# BARAM-DAC 기획·설계 문서

2026년 12월 26일 · @hancheol

BARAM-DAC는 AT32F405와 CS43198, OPA1622로 만드는 80×48 mm USB DAC 겸 이어폰·헤드폰 앰프 보드입니다. 부품 선정, 3D 배치, MCU 핀 배정까지 끝났고 다음 작업은 회로도입니다.

## 프로젝트 개요

이어폰을 주로 쓰는 책상용 USB DAC를 직접 설계하고, 펌웨어까지 직접 만드는 프로젝트입니다. 완제품보다 싸게 만드는 것이 아니라 저잡음 아날로그 설계와 UAC2 펌웨어를 직접 다루는 데 의미를 둡니다.

![BARAM-DAC 3D 모습](images/board-iso.png)

- **사용 방식:** Mac이나 PC에 USB-C로 연결하고, 책상 위에서 버튼과 화면으로 조작합니다.
- **차별점:** USB HS PHY를 내장한 MCU 하나로 UAC2, EQ, 화면을 처리하고, 출력은 이어폰에 맞춰 잡음을 낮춥니다.
- **형태:** 케이스 없는 보드입니다. 스탠드오프로 세워 쓰고, 케이스는 나중에 검토합니다.
- **제작:** JLCPCB 재고 부품으로 조립합니다. LCD는 따로 구매합니다.
- **첫 버전 범위:** 재생, 볼륨, 음소거, EQ 프리셋, 상태 화면. 녹음, 블루투스, 밸런스드 출력은 넣지 않습니다.

## 설계 스펙

출력과 잡음은 계산값이며 아직 측정하지 않았습니다.

| 항목 | 스펙 |
| --- | --- |
| 입력 | USB-C, USB 2.0 High-Speed, UAC2 비동기 |
| 샘플레이트 목표 | 44.1\~192 kHz, 24비트 (MCU I2S 상한 192 kHz) |
| DAC | CS43198, I2S 마스터, 1.8 V 로직 |
| 앰프 | OPA1622, 이득 1배, ±5 V |
| 최대 출력 | 2 Vrms |
| 출력 전력 (채널당) | 16 Ω 약 45 mW, 32 Ω 약 90 mW, 300 Ω 약 13 mW |
| 출력 잡음 | 약 1.5 µVrms (20 kHz 대역, 전원 잡음 제외) |
| 출력 단자 | 3.5 mm 스테레오, 릴레이 뮤트 |
| 화면 | 1.14인치 컬러 LCD, 135×240, ST7789 |
| 조작 | VOL−, VOL+, EQ, MUTE 버튼 |
| 신호 처리 | EQ 프리셋, 크로스피드 |
| 디버그 | SWD + UART 6핀 1.25 mm, BARAM-FTDI-JTAG CN3와 같은 핀맵 |
| 펌웨어 업데이트 | 칩 내장 USB 부트로더 (BOOT0) |
| 크기 | 80×48×1.6 mm, M2 고정 구멍 4개, 4층 기판 |

16 Ω과 32 Ω의 출력은 +5 V LDO의 150 mA 한계로 계산했습니다. 두 채널이 같은 신호를 동시에 최대로 낼 때의 값입니다.

### MCU 사양

AT32F405RCT7-7은 USB HS PHY를 내장해 외부 PHY 없이 UAC2를 구현할 수 있어 선택했습니다.

| 항목 | 사양 |
| --- | --- |
| 코어 | Arm Cortex-M4F, 216 MHz, FPU와 DSP 명령 |
| 메모리 | Flash 256 KB, SRAM 102 KB |
| USB | OTGHS (HS PHY 내장), OTGFS |
| 오디오 | 전이중 I2SF 1개, 반이중 I2S 3개, 8\~192 kHz |
| 통신 | SPI 3개 (36 MHz), QSPI, I2C 3개, UART 최대 8개, CAN |
| ADC / DAC | 12비트 ADC 1개 / 없음 |
| 전원 | 2.4\~3.6 V (USB 사용 시 3.0 V 이상) |
| 패키지 | LQFP-64, 7×7 mm |
| 핀 여유 | GPIO 20개 |

## 시스템 구성

### 신호 블록도

DAC가 클럭 마스터이고 MCU는 I2S 슬레이브로 데이터를 보냅니다. 오실레이터는 MCU를 거치지 않고 DAC에 바로 연결합니다.

![신호 블록도](images/block.png)

### 전원 구성

USB 5 V에서 디지털, DAC, 앰프 전원을 따로 만듭니다. 앰프 전원은 스위칭 전원, LC 필터, LDO를 차례로 거칩니다.

![전원 구성도](images/power.png)

## 아날로그 잡음을 줄인 설계

목표는 이어폰에서 들리지 않는 2 µVrms 이하입니다. 회로, 전원, 배치, 펌웨어에서 각각 잡음원을 줄였습니다.

| 잡음원 | 적용한 방법 |
| --- | --- |
| 스위칭 전원 리플 (1.38 MHz) | TPS65131 → LC 필터 → 저잡음 LDO의 2단 여과. 절전 모드를 꺼 주파수를 고정 |
| 스위칭 전원의 방사 | 전원부를 앰프에서 떨어뜨리고, 실드 캔을 납땜할 자리를 확보 |
| 저항 열잡음 | 신호 경로는 1 kΩ 0.1% 박막 저항. 10 kΩ을 쓰면 저항 잡음이 약 3배 |
| 커패시터 왜곡과 압전 잡음 | 신호 경로는 C0G만 사용하고 X7R은 제외 |
| 볼륨 회로 잡음 | 아날로그 볼륨 대신 DAC 내부 볼륨 사용. 좌우 균형도 유지 |
| 클럭 지터 | DAC를 I2S 마스터로 두고 오실레이터를 DAC 옆에 배치. 쓰는 것 하나만 동작 |
| USB의 8 kHz 전류 변동 | MCU 3.3 V와 DAC 1.8 V LDO를 분리 |
| LCD 백라이트 | 100 kHz PWM을 RC로 걸러 DC로 구동. 전류는 디지털 쪽에서만 순환 |
| LCD SPI 신호 | 직렬 저항을 넣고, 바뀐 부분만 갱신 |
| 디지털 신호의 유입 | 디지털은 왼쪽, 아날로그는 오른쪽. I2S 배선을 약 24 mm에서 17 mm로 단축 |
| 그라운드 | 4층 기판에 끊기지 않는 GND 면 사용. GND는 나누지 않음 |
| 켜고 끌 때의 팝 | 릴레이로 출력을 끊고, 리셋 중에는 음소거 유지 |

### 이득에 따른 잡음 계산

이득은 1배로 정했습니다. 0.5배보다 잡음이 0.5 µV 늘지만 헤드폰까지 구동할 수 있습니다.

| 항목 (µVrms, 20 kHz 대역) | 0.5배 | 1배 |
| --- | --- | --- |
| 저항 (입력 1 kΩ) | 0.70 | 1.15 |
| OPA1622 | 0.59 | 0.79 |
| CS43198 | 0.32 | 0.63 |
| **합계** | **0.97** | **1.53** |
| 최대 출력 | 1 Vrms | 2 Vrms |
| 최대 출력 대비 잡음 | 120 dB | 122 dB |

CS43198 값은 제조사의 130 dB(A) 스펙에서 환산했습니다. 이득은 저항만 바꿔 조정할 수 있습니다.

## 부품과 JLCPCB 재고

아래 부품은 2026년 12월 26일 기준으로 모두 재고가 있습니다. **AT32F405RCT7-7은 81개뿐이라 먼저 확보하는 것이 좋습니다.** 주요 부품 합계는 1대에 약 $26이며, 일반 저항과 커패시터, 기판, 조립비, Extended 부품 수수료, LCD는 뺀 금액입니다.

| 기능 | 품번 | LCSC | 수량 | 재고 | 단가 |
| --- | --- | --- | --- | --- | --- |
| MCU | AT32F405RCT7-7 | [C19674180](https://jlcpcb.com/partdetail/C19674180) | 1 | 81 | $2.72 |
| DAC | CS43198-CNZR | [C1554755](https://jlcpcb.com/partdetail/C1554755) | 1 | 280 | $5.65 |
| 앰프 | OPA1622IDRCR | [C2876559](https://jlcpcb.com/partdetail/C2876559) | 1 | 2,492 | $2.98 |
| ± 스위칭 전원 | TPS65131RGER | [C87663](https://jlcpcb.com/partdetail/C87663) | 1 | 378 | $3.21 |
| +5 V LDO | TPS7A4901DGNR | [C16430](https://jlcpcb.com/partdetail/C16430) | 1 | 27,921 | $1.59 |
| −5 V LDO | TPS7A3001DGNR | [C33835](https://jlcpcb.com/partdetail/C33835) | 1 | 9,662 | $2.79 |
| 1.8 V LDO | LP5907MFX-1.8/NOPB | [C92498](https://jlcpcb.com/partdetail/C92498) | 1 | 11,492 | $0.18 |
| 3.3 V LDO | LP5907MFX-3.3/NOPB | [C80670](https://jlcpcb.com/partdetail/C80670) | 1 | 33,395 | $0.16 |
| 3.6 V LDO (DAC VP) | LN1138B362MR-G | [C236373](https://jlcpcb.com/partdetail/C236373) | 1 | 2,786 | $0.05 |
| 24.576 MHz | OT2EL4C4JI-111OLP-24.576M | [C5203547](https://jlcpcb.com/partdetail/C5203547) | 1 | 8,501 | $0.46 |
| 22.5792 MHz | SX3M22.5792M20F30TNN | [C2901572](https://jlcpcb.com/partdetail/C2901572) | 1 | 543 | $0.50 |
| 12 MHz 크리스털 | X322512MSB4SI | [C9002](https://jlcpcb.com/partdetail/C9002) | 1 | 427,835 | $0.09 |
| I2S 레벨 변환 | SN74AVC4T245RSVR | [C133244](https://jlcpcb.com/partdetail/C133244) | 1 | 74,641 | $0.32 |
| I2C 레벨 변환 | PCA9306DCUR | [C33196](https://jlcpcb.com/partdetail/C33196) | 1 | 25,684 | $0.52 |
| 뮤트 릴레이 | G6K-2F-Y-TR DC5 | [C47190](https://jlcpcb.com/partdetail/C47190) | 1 | 9,594 | $0.97 |
| 3.5 mm 잭 | PJ-320D | [C431535](https://jlcpcb.com/partdetail/C431535) | 1 | 75,165 | $0.05 |
| USB-C | TYPE-C-31-M-12 | [C165948](https://jlcpcb.com/partdetail/C165948) | 1 | 190,336 | $0.19 |
| USB ESD | USBLC6-2SC6 | [C7519](https://jlcpcb.com/partdetail/C7519) | 1 | 29,069 | $0.16 |
| 디버그 커넥터 | 1.25-6PWB | [C2905013](https://jlcpcb.com/partdetail/C2905013) | 1 | 10,026 | $0.05 |
| LCD FPC 커넥터 (양면 접점) | FPC-05FB-8PH20 | [C2856828](https://jlcpcb.com/partdetail/C2856828) | 1 | 10,537 | $0.16 |
| 버튼 6×6×5 mm | K2-1102SP-C4SC-04 | [C127509](https://jlcpcb.com/partdetail/C127509) | 4 | 77,784 | $0.06 |
| 전원 인덕터 4.7 µH | SWPA4020S4R7MT | [C48427](https://jlcpcb.com/partdetail/C48427) | 2 | 34,060 | $0.06 |
| 전원 쇼트키 | MBRM120LT1G | [C32150](https://jlcpcb.com/partdetail/C32150) | 2 | 10,285 | $0.28 |
| 필터 인덕터 후보 4.7 µH | SPH252010H4R7MT | [C96804](https://jlcpcb.com/partdetail/C96804) | 2 | 1,768 | $0.04 |
| 폴리머 47 µF 10 V | T520B476M010ATE035 | [C141441](https://jlcpcb.com/partdetail/C141441) | 4 | 9,536 | $0.58 |
| 신호 저항 1 kΩ 0.1% | RT0603BRD071KL | [C110776](https://jlcpcb.com/partdetail/C110776) | 8 | 888,356 | $0.03 |
| 신호 커패시터 C0G 470 pF | CC0603JRNPO9BN471 | [C106211](https://jlcpcb.com/partdetail/C106211) | 4 | 358,284 | $0.01 |
| 백라이트 PNP | MMBT3906LT1G | [C53444](https://jlcpcb.com/partdetail/C53444) | 1 | 315,487 | $0.02 |
| 릴레이 NPN | MMBT3904 | [C20526](https://jlcpcb.com/partdetail/C20526) | 1 | 3,096,223 | $0.01 |
| 릴레이 다이오드 | 1N4148WS | [C2128](https://jlcpcb.com/partdetail/C2128) | 1 | 3,759,970 | $0.01 |
| USB 기준 저항 12 kΩ 1% | 0402WGF1202TCE | [C25752](https://jlcpcb.com/partdetail/C25752) | 1 | 1,122,961 | $0.01 |
| 플래시 (선택 실장) | W25Q16JVUXIQ | [C2843335](https://jlcpcb.com/partdetail/C2843335) | 1 | 19,809 | $1.47 |

- **JLCPCB에 없는 부품:** 1.14인치 ST7789 LCD(8핀 0.5 mm 플러그인 타입). AliExpress나 국내에서 따로 삽니다.
- **따로 준비할 부품:** M2×6 스탠드오프와 M2×5 나사 각 4개, 필요할 때 붙일 실드 캔.
- **조회하지 않은 부품:** 일반 저항, 디커플링 커패시터, 페라이트 비드, 상태 LED. 회로도에서 값이 정해지면 조회합니다.

## 회로 설계 조건

MCU 핀 배정은 [BARAM-DAC 핀 배정표](pinmap.md)를 따릅니다. 64핀 모두 데이터시트와 대조했습니다.

### 전원

- **TPS65131:** 인덕터 4.7 µH 2개, 쇼트키 2개, 출력 22 µF급, CP 10 nF, CN 4.7 nF(C0G), VREF 220 nF가 필요합니다.
- **±6.5 V 설정 후보:** VPOS는 562 kΩ / 130 kΩ, VNEG는 649 kΩ / 121 kΩ입니다. 데이터시트의 예제 값에서 역산했으므로 공식으로 다시 확인합니다.
- **PSP, PSN:** Low로 묶어 절전 모드를 끕니다.
- **LC 필터:** 4.7 µH와 47 µF 폴리머에서 시작합니다. 공진이 생기지 않는지 시뮬레이션합니다.
- **CS43198 전원:** VA, VCP, VL, VD는 1.8 V, VP는 3.6 V입니다. 2 Vrms 출력에는 VP가 3.3 V 이상이어야 합니다.

### 오디오

- **레벨 변환:** BCLK와 LRCK는 DAC → MCU, DATA와 RESET은 MCU → DAC로 2채널씩 묶습니다.
- **직렬 저항 33 Ω:** 신호를 내보내는 쪽에 둡니다. BCLK와 LRCK는 DAC 쪽, DATA는 MCU 쪽입니다.
- **DAC 부하:** CS43198의 최소 부하는 600 Ω이라 입력 저항 1 kΩ을 쓸 수 있습니다.
- **OPA1622 EN:** 0.95 V 이상이면 켜지므로 3.3 V GPIO로 제어합니다. 풀다운 10 kΩ을 답니다.
- **뮤트 릴레이:** 풀다운으로 리셋 중 음소거를 유지합니다. 코일에 1N4148WS를 답니다.

### LCD와 백라이트

| LCD 핀 | 신호 | 연결 |
| --- | --- | --- |
| 1 | LEDA | 백라이트 PNP 컬렉터 |
| 2 | GND | GND (백라이트 음극 겸용) |
| 3 | RESET | PF5, 풀다운 10 kΩ |
| 4 | RS | PA6 |
| 5 | SDA | PB1, 직렬 33 Ω |
| 6 | SCL | PA5, 직렬 33 Ω |
| 7 | VDD | 3.3 V, 100 nF + 1 µF |
| 8 | CS | PA4, 풀업 10 kΩ |

백라이트는 5 V → 150 Ω → PNP 이미터, 컬렉터 → LEDA로 연결합니다. PB13은 오픈드레인 100 kHz PWM입니다. 2.2 kΩ으로 5 V에 풀업하고, 2.2 kΩ과 4.7 µF로 걸러 베이스에 넣습니다. 전류는 보통 13 mA, 최악 17 mA로 LED 정격 20 mA보다 낮습니다.

### USB와 부팅

- OTGHS1\_R에 12 kΩ 1%를 핀 가까이 둡니다.
- CC1과 CC2에 각각 5.1 kΩ 풀다운을 답니다.
- BOOT0은 3.3 kΩ 이하로 풀다운하고, 3.3 V로 올릴 수 있는 테스트 패드를 둡니다.

## 3D 모습과 배치

왼쪽은 디지털과 조작부, 오른쪽은 아날로그입니다. 돌려 볼 수 있는 모델은 [BARAM-DAC 3D 모델](https://claude.ai/artifact/VSAd4HtdxXV6dseC5q3igR)에 있습니다.

### 위에서 본 모습

![위에서 본 BARAM-DAC](images/board-top.png)

### 사용 모습

![USB와 이어폰을 연결한 BARAM-DAC](images/board-use.png)

### 배치 기준

좌표 원점은 보드 중심이고 단위는 mm입니다.

| 항목 | 위치와 치수 |
| --- | --- |
| 기판 | 80×48, 두께 1.6 |
| 고정 구멍 | M2, (±37.5, ±21.5) |
| USB-C | 왼쪽 변 중앙, y = 0 |
| 3.5 mm 잭 | 오른쪽 변 중앙, y = 0 |
| 디버그 커넥터 | 왼쪽 변, y = −12 |
| LCD 외곽 | 중심 (−16.3, 13), 31.0×17.6 |
| MCU | 중심 (−16.3, −0.4), 1번 핀이 오른쪽 아래 |
| 버튼 4개 | y = −18.3, x = −28.6 / −20.4 / −12.2 / −4 |
| 디지털·아날로그 경계 | x = 0.9 (GND는 나누지 않음) |
| 실드 캔 자리 | 중심 (10, 16.5), 17.2×12.2 |

- LCD, MCU, 버튼 줄은 x = −16.3에 중심을 맞췄습니다. 화면 표시 영역은 패널 구조상 1.55 mm 오른쪽에 있습니다.
- LCD 필름은 왼쪽으로 나와 패널 밑으로 접힙니다. 패널은 2.6 mm 폼으로 띄우고 그 아래에 높이 2 mm FPC 커넥터를 둡니다.
- 부품 간섭 검사는 버튼을 누른 상태까지 통과했습니다. 모델의 배선은 예시입니다.

## 펌웨어 요구 사항

- **USB:** TinyUSB로 UAC2 비동기 재생을 구현합니다. 명시적 피드백을 쓰고 VBUS 감지는 무시로 설정합니다.
- **I2S:** I2SF5를 슬레이브 송신, DMA로 씁니다. PB6 LRCK, PB7 BCLK, PB9 DATA입니다.
- **시작 순서:** 음소거 유지 → 전원 켜기 → DAC 리셋 해제와 설정 → 앰프 켜기 → 안정 대기 → 릴레이 연결. 끌 때는 반대 순서입니다.
- **음량 보호:** 최대 음량 제한, 낮은 시작 음량, 느린 연속 증가를 넣습니다. 이득 1배라 이어폰에는 꼭 필요합니다.
- **EQ:** 프리셋을 바꿀 때 10\~20 ms 겹쳐 전환하고, 올린 만큼 전체 음량을 먼저 낮춥니다.

| 버튼 | 짧게 | 길게 |
| --- | --- | --- |
| VOL− / VOL+ | 0.5 dB 조절 | 연속 조절 (올릴 때는 천천히) |
| EQ | 다음 프리셋 | 메뉴 |
| MUTE | 음소거 | 바로 Flat으로 |

## 남은 확인과 다음 작업

### 회로도 전에 확인

- [ ] CS43198의 전원 인가 순서와 I2C 주소
- [ ] 오실레이터 2개를 DAC 클럭 입력 하나로 전환하는 방법 (출력 끄기 기능 또는 클럭 먹스)
- [ ] CS43198의 의사 차동 출력을 OPA1622에 연결하는 회로. Cirrus CDB43198 평가보드 회로도 참고
- [ ] TPS65131 피드백 저항 공식과 ±6.5 V 출력 전류
- [ ] 구매할 LCD의 실제 데이터시트: LED 정격 전류, SPI 최고 속도
- [ ] LN1138B의 잡음이 DAC VP에 충분히 낮은지

### 다음 작업 순서

1. AT32F405RCT7-7과 LCD를 먼저 확보합니다.
2. 회로도를 그리고 핀 배정표와 넷리스트를 대조합니다.
3. 이 문서의 좌표로 부품을 배치하고 4층으로 배선합니다.
4. 주문 직전에 재고를 다시 확인합니다.
5. 보드가 오면 전원, 클럭, 48 kHz 톤, 잡음 순서로 시험합니다. 백라이트와 LCD를 켜고 끈 스펙트럼도 비교합니다.

## 자료

- [BARAM-DAC 핀 배정표](pinmap.md)
- [BARAM-DAC 3D 모델](https://claude.ai/artifact/VSAd4HtdxXV6dseC5q3igR)
- [BARAM-FTDI-JTAG](https://github.com/chcbaram/baram-ftdi-jtag): 디버그 커넥터 핀맵의 기준
- [AT32F402/405 펌웨어 라이브러리](https://github.com/ArteryTek/AT32F402_405_Firmware_Library): I2SF와 QSPI 예제
- [AT32F405 데이터시트와 레퍼런스 매뉴얼](https://github.com/WeActStudio/WeActStudio.AT32F405_48Pin_CoreBoard)
- [CS43198 데이터시트](https://datasheet.chipsmall.com/CS43198-CNZ/582179.pdf)
- [OPA1622 데이터시트](https://ti.com/lit/gpn/OPA1622)
- [TPS65131 데이터시트](https://www.ti.com/lit/ds/symlink/tps65131.pdf)
- [TPS7A49 제품 페이지](https://www.ti.com/product/tps7a49)
- [1.14인치 LCD 데이터시트 (같은 크기와 핀맵의 Seeed 패널)](https://files.seeedstudio.com/wiki/Display_Gadgets/resources/datasheet/1.14%20Inch%20Display%20Datasheet.pdf)
