# BARAM-DAC 핀 배정표

## 핀 배정

| 핀 | 포트 | 신호 | 묶음 | 기능 (MUX) | 방향 | 연결과 외부 부품 | 칩의 변 | IO |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | VDD | +3V3 | 전원 | 전원 | 전원 | 100nF | 오른쪽 | S |
| 2 | PC13 |  | 여유 |  |  | 출력 3mA 제한, LED 구동 금지 | 오른쪽 | TC |
| 3 | PC14 |  | 여유 |  |  | 5V 입력 금지 | 오른쪽 | TC |
| 4 | PC15 |  | 여유 |  |  | 5V 입력 금지 | 오른쪽 | TC |
| 5 | PF0 | HEXT_IN | 클럭 | HEXT_IN | 입력 | 12MHz 크리스털 | 오른쪽 | FT |
| 6 | PF1 | HEXT_OUT | 클럭 | HEXT_OUT | 출력 | 12MHz 크리스털 | 오른쪽 | FT |
| 7 | NRST | NRST | 전원 | 리셋 | 입력 | 100nF → GND, 테스트 패드 | 오른쪽 | R |
| 8 | PC0 | DAC_SCL | 오디오 | I2C3_SCL (MUX4) | 양방향 | I2C 레벨 변환기 → CS43198, 3.3V 풀업 | 오른쪽 | FTa |
| 9 | PC1 | DAC_SDA | 오디오 | I2C3_SDA (MUX4) | 양방향 | I2C 레벨 변환기 → CS43198, 3.3V 풀업 | 오른쪽 | FTa |
| 10 | PC2 |  | 여유 |  |  |  | 오른쪽 | FTa |
| 11 | PC3 |  | 여유 |  |  | 이어폰 삽입 감지 후보 | 오른쪽 | FTa |
| 12 | VSSA | GND | 전원 | 전원 | 전원 | GND | 오른쪽 | S |
| 13 | VDDA | +3V3A | 전원 | 전원 | 전원 | 페라이트 비드, 1µF + 100nF | 오른쪽 | S |
| 14 | PA0 | MUTE_RELAY | 제어 | GPIO | 출력 | NPN → 뮤트 릴레이, 풀다운 10kΩ (리셋 중 음소거) | 오른쪽 | FTa |
| 15 | PA1 | PWR_EN | 제어 | GPIO | 출력 | TPS65131 인에이블, 풀다운 10kΩ | 오른쪽 | FTa |
| 16 | PA2 | AMP_EN | 제어 | GPIO | 출력 | OPA1622 EN, 풀다운 10kΩ | 오른쪽 | FTa |
| 17 | PA3 |  | 여유 |  |  |  | 위 | FTa |
| 18 | PF4 |  | 여유 |  |  |  | 위 | FT |
| 19 | PF5 | LCD_RESET | LCD | GPIO | 출력 | LCD 3번, 풀다운 10kΩ | 위 | FT |
| 20 | PA4 | LCD_CS | LCD | GPIO | 출력 | LCD 8번, 풀업 10kΩ | 위 | FTa |
| 21 | PA5 | LCD_SCL | LCD | SPI1_SCK (MUX5) | 출력 | LCD 6번, 직렬 33Ω | 위 | FTa |
| 22 | PA6 | LCD_RS | LCD | GPIO | 출력 | LCD 4번 (데이터/명령) | 위 | FTa |
| 23 | PA7 | FLASH_IO1 | 플래시 | QSPI1_IO1 (MUX11) | 양방향 | 외부 플래시, 선택 실장 | 위 | FTa |
| 24 | PC4 | FLASH_IO2 | 플래시 | QSPI1_IO2 (MUX11) | 양방향 | 외부 플래시, 선택 실장 | 위 | FTa |
| 25 | PC5 | FLASH_IO3 | 플래시 | QSPI1_IO3 (MUX11) | 양방향 | 외부 플래시, 선택 실장 | 위 | FTa |
| 26 | PB0 | FLASH_IO0 | 플래시 | QSPI1_IO0 (MUX11) | 양방향 | 외부 플래시, 선택 실장 | 위 | FTa |
| 27 | PB1 | LCD_SDA | LCD | SPI1_MOSI (MUX5) | 출력 | LCD 5번, 직렬 33Ω | 위 | FTa |
| 28 | PB2 | FLASH_SCK | 플래시 | QSPI1_SCK (MUX11) | 출력 | 외부 플래시, 직렬 33Ω | 위 | FT |
| 29 | PB10 | FLASH_CS | 플래시 | QSPI1_CS (MUX13) | 출력 | 외부 플래시, 풀업 10kΩ | 위 | FTf |
| 30 | PB12 |  | 여유 |  |  |  | 위 | FT |
| 31 | VSS | GND | 전원 | 전원 | 전원 | GND | 위 | S |
| 32 | PB13 | LCD_BL_PWM | LCD | TMR1_CH1C (MUX1) | 출력 | 오픈드레인 100kHz, PNP 백라이트, 5V 풀업 2.2kΩ | 위 | FT |
| 33 | OTGHS1_R | USB_RREF | USB | 전용 | 전용 | 12kΩ 1% → GND, 핀 가까이 | 왼쪽 | 전용 |
| 34 | OTGHS1_D- | USB_DM | USB | 전용 | 양방향 | ESD → USB-C, 90Ω 차동 | 왼쪽 | 전용 |
| 35 | OTGHS1_D+ | USB_DP | USB | 전용 | 양방향 | ESD → USB-C, 90Ω 차동 | 왼쪽 | 전용 |
| 36 | VDD | +3V3 | 전원 | 전원 | 전원 | 100nF, USB PHY 전원이라 핀 가까이 | 왼쪽 | S |
| 37 | PC6 |  | 여유 |  |  |  | 왼쪽 | FT |
| 38 | PC7 |  | 여유 |  |  |  | 왼쪽 | FT |
| 39 | PC8 |  | 여유 |  |  |  | 왼쪽 | FT |
| 40 | PC9 |  | 여유 |  |  |  | 왼쪽 | FT |
| 41 | PA8 |  | 여유 |  |  |  | 왼쪽 | FT |
| 42 | PA9 | UART_TX | 디버그 | USART1_TX (MUX7) | 출력 | 디버그 커넥터 6번 | 왼쪽 | FT |
| 43 | PA10 | UART_RX | 디버그 | USART1_RX (MUX7) | 입력 | 디버그 커넥터 5번 | 왼쪽 | FT |
| 44 | PA11 |  | 여유 |  |  |  | 왼쪽 | FT |
| 45 | PA12 |  | 여유 |  |  |  | 왼쪽 | FT |
| 46 | PA13 | SWDIO | 디버그 | SWDIO (MUX0) | 양방향 | 디버그 커넥터 2번 | 왼쪽 | FT |
| 47 | PF6 |  | 여유 |  |  |  | 왼쪽 | FT |
| 48 | PF7 |  | 여유 |  |  |  | 왼쪽 | FT |
| 49 | PA14 | SWCLK | 디버그 | SWCLK (MUX0) | 입력 | 디버그 커넥터 3번 | 아래 | FT |
| 50 | PA15 | BTN_VOL_DN | 버튼 | GPIO / TMR2_CH1 (MUX1) | 입력 | 버튼 → GND, 엔코더 A로 전환 가능 | 아래 | FT |
| 51 | PC10 |  | 여유 |  |  |  | 아래 | FT |
| 52 | PC11 |  | 여유 |  |  |  | 아래 | FT |
| 53 | PC12 | LED_STATUS | 제어 | GPIO | 출력 | 상태 LED, 직렬 1kΩ | 아래 | FT |
| 54 | PD2 |  | 여유 |  |  |  | 아래 | FT |
| 55 | PB3 | BTN_VOL_UP | 버튼 | GPIO / TMR2_CH2 (MUX1) | 입력 | 버튼 → GND, 엔코더 B로 전환 가능 | 아래 | FTf |
| 56 | PB4 | BTN_EQ | 버튼 | GPIO | 입력 | 버튼 → GND | 아래 | FT |
| 57 | PB5 | BTN_MUTE | 버튼 | GPIO | 입력 | 버튼 → GND | 아래 | FT |
| 58 | PB6 | I2S_LRCK | 오디오 | I2SF5_WS (MUX6) | 입력 | CS43198 → 74AVC4T245, DAC 쪽 직렬 33Ω | 아래 | FT |
| 59 | PB7 | I2S_BCLK | 오디오 | I2SF5_CK (MUX6) | 입력 | CS43198 → 74AVC4T245, DAC 쪽 직렬 33Ω | 아래 | FT |
| 60 | PF11 / BOOT0 | BOOT0 | 전원 | 부팅 선택 | 입력 | 풀다운 3.3kΩ 이하, +3V3 테스트 패드 | 아래 | FT |
| 61 | PB8 | DAC_RESET | 오디오 | GPIO | 출력 | 74AVC4T245 → CS43198 RESET, 풀다운 10kΩ | 아래 | FT |
| 62 | PB9 | I2S_DATA | 오디오 | I2SF5_SD (MUX6) | 출력 | 74AVC4T245 → CS43198, MCU 쪽 직렬 33Ω | 아래 | FTf |
| 63 | VSS | GND | 전원 | 전원 | 전원 | GND | 아래 | S |
| 64 | VDD | +3V3 | 전원 | 전원 | 전원 | 100nF + 4.7µF | 아래 | S |

## 확인할 점

| 항목 | 내용 | 상태 |
| --- | --- | --- |
| 칩 방향 | 1번 핀이 오른쪽 아래에 오도록 놓습니다. USB는 왼쪽, LCD는 위, 버튼은 아래, 오디오는 오른쪽으로 나갑니다. | 배정에 반영 |
| 백라이트 핀 5V | PB13은 5V 허용(FT) 핀입니다. 내부 풀업과 풀다운은 끕니다. | 데이터시트 확인 |
| USB VBUS 감지 | VBUS 감지 핀(PB13)을 백라이트에 쓰므로 펌웨어에서 VBUS 무시로 설정합니다. | 펌웨어 |
| USB로 펌웨어 넣기 | 칩 내장 부트로더가 USB(OTGHS1)를 지원하고 12MHz 크리스털이 필요합니다. BOOT0을 3.3V에 연결한 채 전원을 켭니다. | 데이터시트 확인 |
| I2S 클럭 | CS43198이 마스터, I2SF5가 슬레이브 송신입니다. APB2 클럭은 I2SF보다 빨라야 합니다. | 실제 보드에서 시험 |
| 레벨 변환기 방향 | BCLK와 LRCK는 DAC → MCU, DATA와 RESET은 MCU → DAC로 2채널씩 묶습니다. | 회로도에서 확인 |
| 엔코더 전환 | VOL−와 VOL+가 TMR2의 CH1, CH2라 다음 버전에서 엔코더로 바꿀 수 있습니다. | 배정에 반영 |
| OPA1622 EN | 0.95V 이상이면 켜지므로 3.3V 신호로 바로 제어할 수 있습니다. 기준은 OPA1622의 GND 핀입니다. | 데이터시트 확인 |
| 외부 플래시 | 첫 버전 기능에는 필수가 아닙니다. 자리만 두고 필요할 때 실장합니다. | 선택 |
| 앰프 이득 | 1배(최대 2Vrms)로 고정합니다. 이어폰 보호를 위해 펌웨어에 최대 음량 제한을 넣습니다. | 결정 |
| 출처 | AT32F405/402 데이터시트 V2.03, AT32F402/405 레퍼런스 매뉴얼 V2.02, OPA1622 데이터시트 |  |
