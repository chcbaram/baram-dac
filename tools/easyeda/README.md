# 회로도·PCB 생성 도구

`../baram-hpm-jtag/tools/easyeda` 와 `../baram-ecat-h6e/tools/easyeda` 를 이 보드에 맞게 고친 것이다. API 동작은 ecat-h6e 쪽 README 를 본다.

## 회로도

1. `pages/*.py` 에 좌표로 회로를 적는다(도우미는 `sch.py`).
2. `python3 run.py -q` : 쇼트, 끊긴 선, 떠 있는 핀을 검사하고 `build/<PAGE>.js` 를 만든다.
3. EasyEDA MCP 로 `.eprj3` 를 `headless:false`, `half_offline` 으로 열고 `<PAGE>.js` 를 invoke 한다. 달라진 것만 바꾼다. 90초가 지나면 먼저 돌아오고 뒤에서 이어 그린다(끝나면 `build/<PAGE>.done.json`).
4. `nets.js` -> `python3 check_netlist.py`(EasyEDA 넷리스트를 설계, 핀 배정표, 데이터시트 연결과 대조), `erc.js`(회로도 DRC).

- 새 부품은 `python3 setup/geo.py C번호` -> `build/geo_read.js` invoke -> `python3 setup/geo.py merge` 로 핀 좌표를 읽는다.
- `jlc.py` : JLCPCB 재고와 가격. `ids.json` : 문서 UUID.

## PCB (`pcb/`)

좌표는 핸드오프와 같은 mm(원점 = 보드 중심, 위가 +y), 저장은 mil 이다.

1. `rules_4l.js` : 4층과 JLCPCB 규칙(처음 한 번).
2. `import.js` : 회로도 변경을 가져오고 `build/pcb_parts.json` 저장.
3. `python3 pcb/place.py` : 간격, 외곽, 구멍, 실드 틀, LCD 필름 길(`FILM`)과 테이프 자리(`TAPE`), 글자, 핵심 거리(`NEAR`)를 검사하고 `build/place.png`, `build/pcb_apply.js` 를 만든다.
4. `build/pcb_apply.js` : 바뀐 부품만 옮긴다. 잠긴 부품과 사용자가 옮긴 부품(`userMoved`)은 두므로, 먼저 `place.py` 에 반영한다.
   `python3 pcb/jlc_spacing.py` : 부품 몸체, 패드, 보드 끝 간격을 JLCPCB 기준과 대조.
5. `drc.js` -> `python3 pcb/drc.py`. 부품을 옮기면 아래 배선을 다시 한다.

## 배선 (`route/`)

1. `route/export.js` invoke : 패드, 선, 비아를 `build/route_board.json` 으로 저장.
2. `route/plan.py` : 넷별 폭, L3 전원 영역(`ZONES`), 손으로 정한 배선(USB, 전원부, DAC 주변, 크리스털). 고친 뒤 `python3 route/plan.py; python3 route/check.py build/manual.json` 로 간격만 본다(끊긴 넷은 정상).
3. `clang++ -O3 -march=native -std=c++17 route/nr.cpp -o build/nr` : 나머지를 잇는 배선 프로그램. 패드 중심만 시작점과 끝점으로 쓰고, IC 핀에는 긴 방향으로만 드나든다(`rt.pin_axis`).
4. `python3 route/run.py 8 25` (씨앗 8개를 동시에, 길어야 25초) -> `route/tidy.py` (모서리와 작은 직각 계단을 45도로, 핀보다 두꺼운 선은 핀 앞에서 핀 폭으로) -> `route/pour.py 4` (스티칭 비아, 둘러싸인 구역의 GND 비아, 적용 스크립트. numpy 와 scipy 필요. 선만 조금 고쳤을 때는 `route/pour.py 4 keep` 으로 보드에 있는 스티칭 비아를 그대로 둔다) -> `route/check.py build/routes_final.json`.
5. invoke `build/route_dry.js`(바뀔 것만 보기) -> `build/route_apply.js` -> `build/route_pour.js` -> `pcb/drc.js`. 전에 넣은 것과 달라진 선만 바꾸고, 사용자가 그린 선(`userOwn`)은 두고 알려 준다.
6. `route/export.js` 를 다시 invoke -> `python3 route/readback.py; python3 route/check.py build/routes_board.json` (보드에서 다시 읽어 검사) -> `python3 route/poured.py <폴더>` (비아가 면에 닿는지, 떠 있는 조각, 층 그림) -> `python3 route/layers.py <폴더>` (`docs/images/layers.png`).

배선을 사용자가 EasyEDA 에서 고쳤으면: `route/export.js` invoke -> `route/readback.py` -> `route/check.py build/routes_board.json`(회로도와 넷이 다른 핀도 본다. 고치는 중에 U4 13번 핀의 넷이 지워진 적이 있다) -> `route/adopt.py` 로 그 상태를 기준으로 삼는다. 동박을 다시 채운 뒤 `route/power.py` 로 실제 동박의 연결과 전원 저항을 본다.

`python3 route/view.py <routes.json> <그림.png> x0 y0 x1 y1 [배율] [층]` 은 일부를 크게 그린다.

## 생산 파일

1. `pcb/production.js` invoke (원본을 `build/prod/` 에 저장).
2. `python3 pcb/production.py build/prod` -> `hardware/production/` 에 거버 zip, BOM, CPL. EasyEDA 가 비아 구멍을 두 파일에 두 번 넣으므로 하나를 부품 구멍만 있는 것으로 바꾼다.
3. `python3 pcb/gerber_check.py ../../hardware/production/Gerber_BARAM-DAC_R1.0.zip <그림 폴더>` : 거버를 따로 그려 넷 연결·단락, 구멍, 외곽, 마스크, 페이스트를 보드와 대조. 먼저 `route/export.js`, `route/readback.py` 로 보드를 읽어 둔다.

## 그 밖

- `logo.json` : 바람 로고 윤곽(baram-ecat-h6e 에서 복사). 자리와 크기는 `place.py` 의 `LOGO`.
- `shield_mask.js` : 실드 캔 납땜 띠의 솔더마스크를 연다(처음 한 번).
- `view3d.js` : 3D 보기를 `build/PCB_3D.png`(비스듬히), `PCB_3D_top.png`(위에서) 로 저장. `hide.js` : 부품 번호 숨기기. `parts.js` : 좌표 읽기만.
- `stackup.py <.epcb2>` : 물리 적층을 JLC04161H-7628 4층으로 바꾼다. 층 수를 4로 바꿔도 적층은 2층으로 남아 3D 아랫면이 이상하게 보이고, 적층을 저장하는 API 는 동작하지 않아 파일을 고친다. EasyEDA 에서 먼저 저장하고 실행하면 열린 창이 바로 다시 읽는다.
- `model3d.js` : 라이브러리에 3D 모델이 없는 U5, U6 에 같은 HVSSOP-8 모델을 넣는다(회로도와 PCB). 두 부품을 다시 만들면 한 번 더 실행한다.
