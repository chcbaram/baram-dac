# BARAM-DAC

AT32F405 + CS43198 + OPA1622 로 만드는 80 x 48 mm USB DAC 겸 이어폰·헤드폰 앰프. EasyEDA Pro 로 회로도와 PCB 를 만든다.

- **이어서 작업할 때는 먼저 `docs/STATUS.md` 를 읽는다.** 진행 상태와 남은 일이 있다.
- 결정과 이유, 핸드오프에서 바꾼 것: `docs/changes.md`
- 핸드오프 원본: `docs/handoff/` (고치지 않는다. 바뀐 내용은 `docs/changes.md` 에 적는다)
- 블록도: `docs/images/block-board.svg`, `block-function.svg` (`gen_images.py` 로 만든다)
- 회로도·PCB 생성 도구: `tools/easyeda/README.md`
- 작업 단계가 끝날 때마다 `docs/STATUS.md` 를 갱신한다.

## 전제

- 펌웨어는 **FreeRTOS** 를 쓴다(사용자 결정). USB·I2S DMA 인터럽트는 RTOS 함수를 부를 수 있는 가장 높은 우선순위에 둔다.
- 고정 구멍은 **M3 서포트**를 쓴다(사용자 결정). 구멍 3.2 mm, 가장자리에서 3 mm, 반지름 3.1 mm 안에 부품을 두지 않는다.

## 도면 규칙 (baram-hpm-jtag, baram-ecat-h6e 와 같음)

- 블록은 격자에 맞추고 여백을 고르게, 같은 회로는 같은 모양으로 그린다. 한 블록 안의 GND 심볼은 같은 높이.
- 전원 심볼은 위, GND 는 아래. IC 핀에서 짧은 선을 빼 오각형 넷 포트를 붙인다. 안 쓰는 핀은 NC(X) 표시.
- 실크: 부품 번호는 숨기고 기능 이름, 1번 핀·극성 표시, 보드 이름/리비전만 남긴다.
- **수정은 바뀐 부분만 한다.** 사용자가 옮기거나 고친 것을 덮어쓰지 않는다. 잠근(Lock) 부품은 옮기지 않는다.
- 치수는 mm 로 말한다. 배치는 라우팅이 쉬운 쪽을 우선한다.

## 부품

- JLCPCB 재고를 확인한다(`tools/easyeda/jlc.py`). 같은 사양이면 Basic 부품.
- 아날로그 신호 경로에는 0.1 % 박막 저항과 C0G 만 쓴다.

## 주의

- 커밋/푸시는 요청이 있을 때만. 커밋 메시지와 PR 에 Claude 서명을 넣지 않는다.
- EasyEDA 는 창을 띄워(`headless:false`) half_offline 로 연다.
- `../baram-hpm-jtag`, `../baram-ftdi-jtag`, `../baram-ecat-h6e` 는 읽기 전용이다.
