# BARAM-DAC

이어폰에서 잡음이 들리지 않는 것을 목표로 만드는 USB DAC 겸 이어폰·헤드폰 앰프입니다. PC 나 Mac 에 USB-C 로 연결하고, 책상 위에서 버튼과 작은 LCD 로 조작합니다.

<img src="docs/images/board-3d.png" width="760" alt="BARAM-DAC R1.0 3D 모습. 왼쪽 BOOT·RESET 버튼, USB-C 와 디버그 커넥터, 아래 버튼 4개, 오른쪽 3.5 mm 잭">

> **현재 상태:** 하드웨어 R1.0 설계와 생산 파일까지 끝났습니다. 아직 제작해서 동작을 확인하지 않았고, 펌웨어도 없습니다. 아래 출력과 잡음은 계산값이며 측정한 값이 아닙니다.

## 프로젝트 개요

- **USB 부터 앰프까지 한 보드에 있습니다.** USB High-Speed PHY 가 들어 있는 MCU 하나로 USB 오디오(UAC2), EQ, 화면을 처리합니다. 외부 USB 칩이 없습니다.
- **잡음을 줄이는 데 맞춘 설계입니다.** 스위칭 전원은 LC 필터와 저잡음 LDO 로 두 번 거르고, 클럭은 DAC 옆 오실레이터에서 만듭니다. 아날로그 신호 경로에는 0.1 % 박막 저항과 C0G 커패시터만 씁니다.
- **펌웨어는 FreeRTOS 로 만들 예정입니다.** 첫 버전은 재생, 볼륨, 음소거, EQ 프리셋, 상태 화면입니다.
- **AI 와 함께 설계했습니다.** Claude Code 를 EasyEDA Pro 에 연결해 회로도, 배치, 배선, 검사를 진행했습니다. 그때 쓴 스크립트가 [`tools/easyeda`](tools/easyeda/README.md) 에 있습니다.
- **JLCPCB 조립을 기준으로 했습니다.** 부품은 JLCPCB 재고품이고 윗면에만 있습니다. LCD 는 따로 삽니다.

## 주요 사양

| 항목 | 내용 |
|---|---|
| MCU | AT32F405RCT7-7 (Cortex-M4F 216 MHz, 플래시 256 KB, SRAM 102 KB, LQFP-64) |
| USB | USB-C, USB 2.0 High-Speed (MCU 내장 PHY), UAC2 비동기 |
| DAC | CS43198, I2S 마스터 |
| 앰프 | OPA1622, 이득 1배, ±5 V |
| 샘플레이트 | 목표 44.1 ~ 192 kHz, 24비트 |
| 클럭 | 24.576 MHz, 22.5792 MHz 오실레이터. 쓰는 것 하나만 켬 |
| 출력 | 3.5 mm 스테레오, 최대 2 Vrms (계산값) |
| 출력 전력 | 채널당 16 Ω 약 45 mW, 32 Ω 약 90 mW, 300 Ω 약 13 mW (계산값) |
| 출력 잡음 | 약 1.5 µVrms, 20 kHz 대역, 전원 잡음 제외 (계산값) |
| 팝 차단 | 릴레이로 출력을 끊음. 리셋 중에는 음소거 유지 |
| 화면 | 1.14인치 컬러 LCD, 135 × 240, ST7789 |
| 외부 플래시 | QSPI 16 MB (W25Q128JV) |
| 버튼 | VOL−, VOL+, EQ, MUTE, BOOT, RESET |
| 보호 | USB·헤드폰 ESD, 복귀형 퓨즈 (유지 1.1 A) |
| 펌웨어 다운로드 | USB 부트로더 (BOOT 를 누른 채 RESET), SWD |
| 기판 | 80 × 48 mm, 4층, 1.6 mm, M3 홀 4개 (간격 74 × 42 mm) |

## 블록도

### 보드

<a href="docs/images/block-board.svg"><img src="docs/images/block-board.svg" width="900" alt="BARAM-DAC 보드 블록도"></a>

### 기능

<a href="docs/images/block-function.svg"><img src="docs/images/block-function.svg" width="900" alt="BARAM-DAC 기능 블록도"></a>

## 디버그 커넥터 (CN2, 1.25 mm 6핀)

| 핀 | 신호 |
|---|---|
| 1 | 3V3 |
| 2 | SWDIO |
| 3 | SWCLK |
| 4 | GND |
| 5 | TX (MCU 출력) |
| 6 | RX (MCU 입력) |

[BARAM-HPM-JTAG](https://github.com/chcbaram/baram-hpm-jtag) 의 CN3 과 1:1 케이블로 연결합니다. [BARAM-FTDI-JTAG](https://github.com/chcbaram/baram-ftdi-jtag) 은 R1.1 부터 같은 순서이고, R1.0 은 5번과 6번이 반대입니다.

MCU 핀 배정은 [핀 배정표](docs/handoff/pinmap.md) 에 있습니다. 그 뒤에 바뀐 핀은 [결정과 이유](docs/changes.md) 에 적었습니다.

## 보드 윗면

<img src="docs/images/board-top.png" width="760" alt="BARAM-DAC R1.0 윗면 3D 모습">

왼쪽은 디지털과 조작부, 오른쪽은 아날로그입니다. 위쪽 네모 테두리는 전원부 실드 캔 자리이며, 첫 보드에는 달지 않습니다.

## 배선

<img src="docs/images/layers.png" width="760" alt="네 층의 배선과 동박. L1 부품과 신호, L2 GND, L3 전원 영역, L4 신호 일부">

GND 는 디지털과 아날로그로 나누지 않고 L2 한 면을 같이 씁니다. 선 폭과 층별 쓰임은 [결정과 이유](docs/changes.md) 의 '배선'에 있습니다.

## 생산 파일

[`hardware/production`](hardware/production) 에 JLCPCB 주문용 거버, BOM, 부품 좌표(CPL)가 있습니다. 부품은 65종 172개이고 모두 윗면입니다. LCD 는 따로 삽니다.

| 주문 옵션 | 고를 값 |
|---|---|
| Layers / 두께 | 4층, 1.6 mm |
| **Specify Stackup** | **Yes, JLC04161H-7628** (USB 90 옴 배선 폭이 이 적층 기준) |
| 구리 두께 | 바깥 1 oz, 안쪽 0.5 oz (기본값) |
| 표면 처리와 색 | ENIG + 초록색 권장 (DAC 의 핀 간격이 0.4 mm). 파란색은 Economic 조립에서 무연 HASL 만 됨 |
| Via Covering | Plugged |
| 비아 | 0.2/0.45, 0.3/0.6 mm 관통. 비아 크기 옵션은 기본값 |
| 조립 | Economic, Top Side, Confirm Parts Placement = Yes |

- 거버를 따로 그려 넷 116개의 연결과 단락을 검사했습니다. 실물 검증은 아직입니다.
- 주문할 때 미리보기에서 부품 방향을 확인합니다.
- 전원부 실드 캔은 BOM 에 없습니다. 첫 보드에는 달지 않습니다.

## 폴더

| 위치 | 내용 |
|---|---|
| [`hardware/BARAM-DAC`](hardware/BARAM-DAC) | EasyEDA Pro 프로젝트 (회로도 4페이지, PCB) |
| [`hardware/production`](hardware/production) | 거버, BOM, CPL |
| [`docs/STATUS.md`](docs/STATUS.md) | 진행 상태, 남은 일 |
| [`docs/changes.md`](docs/changes.md) | 설계 결정과 이유, JLCPCB 기준 대조 |
| [`docs/handoff`](docs/handoff/design.md) | 처음 기획·설계 문서 |
| [`tools/easyeda`](tools/easyeda/README.md) | 회로도·배치·배선 생성, 검사 스크립트 |

블록도는 `python3 docs/images/gen_images.py` 로 다시 만듭니다.

## 라이선스

[MIT](LICENSE)
