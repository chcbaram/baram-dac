"""EasyEDA 넷리스트(build/easyeda.net) <-> 설계(build/netlist.json) <-> 핀 배정표(docs/handoff/pinmap.md) <-> 데이터시트에서 옮긴 핵심 연결 대조"""
import re,json,os
from sch import OUT
t=open(OUT+'/easyeda.net',encoding='utf-8-sig').read().replace('\r','')
E={}
for m in re.finditer(r'^\(\n(.*?)\n\)',t,re.S|re.M):
    L=m[1].split('\n'); E[L[0].strip()]={re.match(r'(\S+?)-(\S+)',x)[0].replace('-','.',1) for x in L[1:] if x.strip()}
D={k:set(v) for k,v in json.load(open(OUT+'/netlist.json')).items()}
D={k:v for k,v in D.items() if len(v)>1 or not k.startswith('$')}; E={k:v for k,v in E.items() if len(v)>1 or not k.startswith('$')}
bad=0; sd={frozenset(v):k for k,v in D.items()}; se={frozenset(v):k for k,v in E.items()}
for s,k in sd.items():
    if s not in se: bad+=1; print('설계에만',k,sorted(s-E.get(k,set())),'<>',sorted(E.get(k,set())-s))
    elif not k.startswith('$') and se[s]!=k: bad+=1; print('이름 다름',k,se[s])
for s,k in se.items():
    if s not in sd and k not in D: bad+=1; print('EasyEDA 에만',k,sorted(s))
print('넷',len(D),len(E),'설계<>EasyEDA 불일치',bad); total=bad
pin={p:k for k,v in E.items() for p in v}
# 1) MCU 64핀 <-> 핀 배정표. 표에 없던 것은 오실레이터 전환 2핀뿐
bad=n=0; add={'10':'OSC_24M_EN','11':'OSC_22M_EN'}
for l in open(OUT+'/../../../docs/handoff/pinmap.md'):
    c=[x.strip() for x in l.split('|')]
    if len(c)<9 or not c[1].isdigit() or int(c[1])>64: continue
    n+=1; want=add.get(c[1],c[3] or None); got=pin.get('U1.'+c[1])
    if want!=got and not(c[1]=='33' and got and got.startswith('$')): bad+=1; print('MCU 핀',c[1],c[2],'표:',want,'회로:',got)
print('핀 배정표',n,'핀, 불일치',bad); total+=bad+(n!=64)
# 2) 핵심 연결. 값은 각 부품 데이터시트의 핀 번호로 적었다(회로도 생성 코드와 따로)
bad=0
W={'USB_DP':'CN1.A6 CN1.B6 U12.3 U12.4 U1.35','USB_DM':'CN1.A7 CN1.B7 U12.1 U12.6 U1.34','CC1':'CN1.A5 R101.1','CC2':'CN1.B5 R102.1',
 'BST_SW':'U4.1 U4.24 L1.2 D1.2','INV_SW':'U4.13 U4.14 L2.1 D2.1','BSW':'U4.7 Q1.1','FBP':'U4.22 R103.2 R104.1 C115.2','FBN':'U4.16 R105.2 R106.1 C123.2','VREF_NEG':'U4.17 C119.1 R106.2','CP':'U4.21 C117.1','CN':'U4.18 C118.1',
 '+6V5':'U4.23 D1.1 C112.1 C113.1 C114.1 R103.1 C115.1 L3.1','-6V5':'U4.15 D2.2 C120.1 C121.2 C122.1 R105.1 C123.1 L4.1','PWR_EN':'U1.15 R206.1 U4.8 U4.10 U5.5 U6.5',
 'DAC_MCLK':'R409.2 R412.2 U2.37','DAC_SCLK':'U2.34 R413.1','DAC_LRCK':'U2.38 R414.1','DAC_BCLK_B':'R413.2 U10.15','DAC_LRCK_B':'R414.2 U10.14','DAC_SDIN':'U10.13 U2.2','DAC_RST':'U10.12 U2.28 R401.1',
 'I2S_BCLK':'U10.6 U1.59','I2S_LRCK':'U10.7 U1.58','I2S_DATA':'U1.62 R212.1','I2S_DATA_R':'R212.2 U10.8','DAC_RESET':'U1.61 U10.9 R208.1','DAC_SCL':'U1.8 U11.6 R405.2','DAC_SDA':'U1.9 U11.5 R406.2','DAC_SCL_B':'U11.3 U2.1 R403.2','DAC_SDA_B':'U11.4 U2.39 R404.2',
 'DAC_FILTP':'U2.5 C406.2','DAC_FILTN':'U2.6 C407.2','DAC_VAN':'U2.9 C407.1 C417.1','FLYP_VA':'U2.10 C408.1','FLYN_VA':'U2.11 C408.2','VCP_FILTP':'U2.21 C418.1','VCP_FILTN':'U2.18 C419.1','FLYP_VCP':'U2.24 C409.1','FLYC_VCP':'U2.23 C409.2 C410.1','FLYN_VCP':'U2.20 C410.2',
 'DAC_OUT_L':'U2.14 R415.1','DAC_OUT_R':'U2.16 R419.1','REF_L':'U2.13 R416.2 C420.2 R417.1 R424.1','REF_R':'U2.17 R420.2 C422.2 R421.1 R425.1','INP_L':'R415.2 R416.1 C420.1 U3.5','INP_R':'R419.2 R420.1 C422.1 U3.1','INN_L':'R417.2 R418.1 C421.1 U3.6','INN_R':'R421.2 R422.1 C423.1 U3.10',
 'AMP_L':'U3.7 R418.2 C421.2 K1.5','AMP_R':'U3.9 R422.2 C423.2 K1.4','HP_L':'K1.6 CN4.4 D4.1','HP_R':'K1.3 CN4.3 D5.1','AMP_EN':'U1.16 R207.1 U3.8','MUTE_RELAY':'U1.14 R205.1 R423.1','RLY_COIL':'K1.8 D3.2 Q3.3','+5VA':'U3.2 C424.1 C425.1 U5.1 R107.1 C126.1 C127.1 C128.1','-5VA':'U3.4 U3.11 C426.1 C427.1 U6.1 R109.1 C132.1 C133.1 C134.1',
 'LCD_LEDA':'CN3.8 Q2.3','LCD_RESET':'CN3.6 U1.19 R302.1','LCD_RS':'CN3.5 U1.22','LCD_SDA_R':'CN3.4 R210.2','LCD_SCL_R':'CN3.3 R209.2','LCD_CS':'CN3.1 U1.20 R301.2','LCD_BL_PWM':'U1.32 R303.2 R304.1','SWDIO':'CN2.2 U1.46','SWCLK':'CN2.3 U1.49','UART_RX':'CN2.6 U1.43','UART_TX':'CN2.5 U1.42',
 'FLASH_CS':'U13.1 U1.29 R307.2','FLASH_IO0':'U13.5 U1.26','FLASH_IO1':'U13.2 U1.23','FLASH_IO2':'U13.3 U1.24','FLASH_IO3':'U13.7 U1.25','FLASH_SCK_R':'U13.6 R211.2','BTN_VOL_DN':'SW1.4 U1.50','BTN_VOL_UP':'SW2.4 U1.55','BTN_EQ':'SW3.4 U1.56','BTN_MUTE':'SW4.4 U1.57','BOOT0':'U1.60 R202.1 SW5.4','NRST':'U1.7 C209.1 SW6.2'}
for k,v in W.items():
    if E.get(k)!=set(v.split()): bad+=1; print('연결 다름',k,sorted(E.get(k,set())^set(v.split())))
G='U1.12 U1.31 U1.63 U2.8 U2.12 U2.15 U2.19 U2.30 U2.35 U2.36 U2.41 U3.3 U4.2 U4.3 U4.9 U4.11 U4.19 U4.25 U5.4 U5.9 U6.4 U6.9 U10.1 U10.4 U10.10 U10.11 U10.16 U11.1 U12.2 K1.2 K1.7 CN4.1 CN4.2 CN3.7 CN2.4 C113.2 C121.1 C124.2 C130.1 R424.2 R425.2 SW1.1 SW2.1 SW3.1 SW4.1 D4.2 D5.2 U13.4 U13.9'
P={'GND':G,'+1V8':'U2.4 U2.31 U10.2 U11.2 X2.4 X3.4 U9.5','+1V8A':'U2.7 U2.25','+3V6':'U2.26 U8.5 U9.1 U9.3','+3V3':'U13.8 C304.1 R307.1 U1.1 U1.36 U1.64 U10.3 U10.5 CN2.1 U7.5','VBUS':'Q1.2 U4.5 U4.6 K1.1 D3.1 U7.1 U8.1 F1.2 C101.1','VBUS_C':'CN1.A4B9 CN1.B4A9 F1.1 U12.5'}
for k,v in P.items():
    m=set(v.split())-E[k]
    if m: bad+=1; print('전원 핀 빠짐',k,sorted(m))
one=[k for k,v in E.items() if len(v)==1]; bad+=len(one); print('핵심 연결',len(W)+len(P),'넷, 불일치',bad,'핀이 하나뿐인 넷',one); total+=bad
print('합계 오류',total)
