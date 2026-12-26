"""PCB 배치. 좌표는 핸드오프와 같은 mm (원점 = 보드 중심, +x 오른쪽, +y 위). 80 x 48 mm.
사용: python3 pcb/place.py -> 겹침/외곽/구멍/핵심 거리 검사, build/place.json, build/place.png(미리보기), build/pcb_apply.js
이후 build/pcb_apply.js 를 EasyEDA 에서 실행(invoke codeFile). 잠긴(Lock) 부품과 사용자가 옮긴 부품은 옮기지 않는다."""
import json,os,math
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B=R+'/build/'
PARTS={p['ref']:p for p in json.load(open(B+'pcb_parts.json'))}
W,H=80,48; EX,EY=W/2,H/2
def out(x,y): return round((x+EX)/.0254,4),round((y-EY)/.0254,4)   # mm -> EasyEDA mil (원점 왼쪽 위, 아래가 -)
pos,txt,box,lin={},[],[],[]
def P(r,x,y,rot=0): assert r in PARTS and r not in pos,r; pos[r]=(x,y,rot)
LWS={1.0:.2,1.2:.2,1.5:.3,2.5:.4}
def tw(s,sz): return len(s)*sz*.98-.25*sz+LWS[sz]
def T(s,x,y,sz=1.0,rot=0,la=3,left=False): txt.append((s,x+(tw(s,sz)/2 if left else 0),y,sz,LWS[sz],rot,la))
def rows(x,y,dy,*items):
    for i,(r,rot) in enumerate(items): P(r,x,y+dy*i,rot)
# ---- 고정 구멍: M3 서포트. 가장자리에서 3 mm (baram-ecat-h6e 와 같은 값), 구멍 3.2, 패드 5.4, 서포트·나사 머리 반지름 3.2
HOLE_D,HOLE_PAD,HOLE_KEEP=3.2,5.4,3.1
HOLES=[(sx*(EX-3),sy*(EY-3)) for sy in(1,-1) for sx in(-1,1)]
# ---- 왼쪽 변: USB-C(데이터시트 기준 몸체가 0.46 나옴), 디버그. M3 서포트 자리를 내느라 USB 를 0.6 위로
UY=.6
P('CN1',-35.25,UY,270); P('CN2',-36.38,-11.25,270)
P('F1',-29.65,3.9); P('U12',-29.6,UY,270); P('C101',-25.65,3.45); P('C102',-30.3,6.2,180); P('R102',-30.3,-1.7); P('R101',-30.3,-2.95)   # CC 저항은 CN1.B4A9(VBUS_C) 비아 오른쪽
for i,n in enumerate(('3V3','DIO','CLK','GND','TX','RX')): T(n,-33.85,-11.25+1.25*(2.5-i),1.0,left=True)
T('LCD 1.14"',-23.5,21.4,1.5); T('TAPE 2.6 mm',-23.5,18.6,1.0); T('<- FPC FOLD',-25.9,14.2,1.0); T('TAPE',-16.7,8.95,1.0,90)
for n in(1,8): T(str(n),-15.75,14.2+(4.5-n)*.5,1.0)   # LCD 패널의 핀 번호(커넥터 핀 = 9 - n). 필름이 들어가는 입구, 핀과 같은 높이
# ---- LCD (중심 -16.8, 14.2 / 31.0 x 17.6). 필름은 왼쪽으로 나와 패널 밑으로 접힌다. 끝이 왼쪽 변에서 21 mm. 폼 양면테이프 2.6 mm 로 띄운다. 밑의 부품은 2 mm 이하
TAPE=[(-32.0,17.2,-15.5,22.8),(-17.9,7.0,-15.5,10.9)]   # 테이프 붙일 곳(부품 금지)
# 접힌 필름이 지나는 길(부품 금지). 왼쪽 변에서 13 mm 까지 폭 9.3(위 5.8, 아래 3.5), 그다음 커넥터까지 폭 4.5. 여유 포함
FILM=[(-32.8,10.6,-19.2,20.2),(-19.2,11.4,-15.25,17.0)]
# 필름 길이: 바짝 접으면 끝이 LCD 왼쪽 변에서 21.0 +-0.5. 커넥터에 끝까지(2.1) 꽂으면 19.4 + 내려가는 만큼 0.15 -> 남는 길이 약 1.4(최소 0.9)
LCD=(-32.3,5.4,-1.3,23.0)
P('CN3',-11.5,14.2,270)
P('C302',-7.6,12.8); P('C301',-7.6,11.55); P('FB301',-7.3,10.1,180); P('R301',-7.6,14.05,180); P('R302',-7.6,15.3)
P('Q2',-6.75,17.65); P('R305',-2.9,18.8,180); P('C303',-2.9,17.55,180); P('R304',-2.9,16.3,180); P('R303',-2.9,15.05,180)
P('U13',-24.1,7.85,270); P('C304',-19.1,9.75); P('R307',-19.1,8.5)
# ---- MCU (1번 핀이 오른쪽 아래)
MX,MY=-16.3,-.4
P('U1',MX,MY,180)
P('R211',-18.8,5.7,90); P('R210',-17.3,5.7,90); P('R209',-14.9,5.7,90)
P('R201',-22.3,3.2,180); P('C204',-22.25,1.0,180); P('C203',-22.25,-.25,180)
P('C206',-9.89,1.398); P('C205',-9.89,2.648); P('FB201',-7.3,2.0,180)
P('R205',-9.8,3.9); P('R206',-9.8,5.15); P('R207',-9.8,6.4)
P('X1',-7.9,-1.3); P('C207',-7.75,-4.1); P('C208',-4.7,-.449); P('C202',-9.89,-4.3); P('C209',-7.75,-5.4)
P('C201',-12.3,-6.0,180); P('R212',-14.1,-6.5,270); P('R208',-11.9,-7.4); P('R202',-17.5,-6.4,180)
P('R306',-19.9,-10.1); P('LED1',-16.3,-10.1,180)
# 3.3 V LDO: 핸드오프는 아날로그 쪽(15.5, 3.7)이었으나 디지털 전류가 아날로그 GND 로 돌지 않게 경계 왼쪽으로
P('U7',-3.55,5.2); P('C104',-4.1,2.9); P('C103',-2.0,2.9)
# ---- 버튼
for r,x,n in(('SW1',-28.6,'VOL-'),('SW2',-20.4,'VOL+'),('SW3',-12.2,'EQ'),('SW4',-4.0,'MUTE')): P(r,x,-18.3,270); T(n,x+(.4 if r=='SW1' else 0),-12.6,1.2)   # 신호 핀(4)이 MCU 쪽
# 부트, 리셋 버튼: USB 위 빈자리. 쓰는 핀(2, 4)이 오른쪽(MCU 쪽). M3 서포트와 접힌 LCD 필름(왼쪽 변에서 약 1.3 나옴)을 피한다
P('SW5',-37.0,14.8); P('SW6',-37.0,10.05); T('BOOT',-33.523,14.983,1.0,90); T('RST',-33.523,10.03,1.0,90)   # 글자는 사용자가 정한 자리. USB-C 글자는 사용자가 지웠다
# ---- 경계(x 0.9): 레벨 변환
P('U11',3.7,2.65); P('R402',.85,.65); P('C403',.864,2.001,180); P('R405',.85,3.28); P('R406',.85,4.53)
P('U10',0.4,-4.2,180); P('C402',1.36,-1.9); P('C401',-0.7,-1.9,180); P('R401',2.2,-6.35)
P('C404',3.38,-2.05,180); P('R413',3.38,-3.4,180); P('R414',3.38,-5.0,180)   # C404 는 U2.31(+1V8) 옆
# ---- DAC: 디지털 핀이 왼쪽, 출력 핀이 오른쪽
P('U2',7.5,-4.0,90)
P('R403',6.9,3.0,180); P('R404',6.9,4.25,180)
# CS43198 데이터시트 8.2: 작은 용량이 핀에 가장 가깝게, FILT+ - VA, FILT- - -VA, VCP_FILT - GNDCP 를 짧게. 1.3 간격 한 줄
P('C414',6.12,.1,90); P('C416',7.42,.1,90); P('C409',8.92,.1,270); P('C418',10.22,.1,90); P('C410',11.52,.1,270)
P('C413',6.94,1.75); P('C419',11.8,-1.6); P('C408',11.5,-6.8,180)
P('C405',5.49,-8.55,270); P('C406',7.01,-9.12,90); P('C407',9.92,-8.84,180); P('C415',10.34,-10.37); P('C417',12.15,-9.26,270)   # FILT+(5번), FILT-(6번) 패드를 핀 쪽에. VA(7번)는 C407 두 패드 사이로 내려가 C415, C406 으로
P('X2',1.4,-9.4); P('C411',-2.05,-8.524,180); P('R407',-0.15,-12.1); P('R408',2,-12.1); P('R409',4.24,-8.65,90)
P('X3',7.3,-12.9,90); P('C412',4.4,-14.0,180); P('R411',10.45,-13.2); P('R410',10.45,-14.45,180); P('R412',4.24,-10.8,90)
# ---- 앰프: R 채널이 위, L 채널이 아래로 y -4.2(U2 출력 핀 가운데)에 대칭
AY=-4.2
P('U3',21.19,AY,270)
for s,a in((1,('R419','R420','C422','R421','R422','C423')),(-1,('R415','R416','C420','R417','R418','C421'))):
    P(a[0],12.637,AY+s*1.17); P(a[1],15.66,AY+s*1.17,180); P(a[2],15.66,AY+s*2.95,180); P(a[3],21.9,AY+s*2.95); P(a[4],25.0,AY+s*1.26); P(a[5],25.0,AY+s*2.95)
P('C424',18.178,AY+.63,180); P('C426',18.178,AY-.63,180); P('C425',18.81,AY+2.95); P('C427',18.81,AY-2.95)
# ---- 릴레이와 잭 (잭 몸체 앞면이 보드 끝, 노즈 2 mm 가 나옴)
P('CN4',32.5,0,180); P('D4',30.025,-5.56); P('D5',33.376,-5.56,180); P('K1',31.7,-11.25,90); P('Q3',24.5,-15.05,180); P('R423',21.7,-15.05); P('D3',24.5,-12.5)   # 릴레이는 잭 핀 4, 3 의 가운데(x 31.7). D4, D5 의 신호 패드는 잭 핀 중심선 위라 잭-TVS-릴레이가 곧은 선 하나다. 릴레이 왼쪽 빈자리의 아래쪽(위쪽은 AMP_L, HP_L 길). Q3 드레인은 K1.8 과 같은 높이
P('R424',26.3,3.05); P('R425',26.3,4.3)
T('PHONES',36.8,5.9)
# ---- 3.6 V, 1.8 V LDO
P('U9',14.6,3.5); P('C108',13.55,1.2); P('C107',15.65,1.2); P('U8',18.8,3.5,180); P('C106',17.75,1.2); P('C105',19.85,1.2)   # 같은 모양, 4.2 간격
P('FB103',9.55,3.0,180); P('C109',9.1,4.5)
# ---- +-6.5 V 전환 전원 (실드 안). U4 를 중심으로 승압(왼쪽 위)과 반전(오른쪽 아래)을 점대칭으로. 작은 부품은 가로 2.15, 세로 1.25 격자, U4 몸체에서 1.0 이상(JLCPCB 조립 기준)
UX,UY4=10.7,15.3   # 아날로그(아래쪽)에서 멀어지게 실드 안에서 위로 붙인다
def S(r,dx,dy,rot=0): P(r,UX+dx,UY4+dy,rot)
S('U4',0,0)
S('L1',-5.8,3.61); S('D1',-1.7,4.79,270); S('C112',1.95,6.19)            # 승압: L - D - 출력 커패시터. C111.1 - L1 - D1.2 를 한 줄에
S('L2',6.1,-4.07); S('D2',2.0,-5.25,270); S('C120',-1.82,-6.44,180)     # 반전: 13, 14번 핀 바로 아래에 D2, D2 와 L2 를 한 줄에
for y,row in((4.5,(('R104',180),('R103',180),('C115',0))),(3.25,(('C117',0),('C118',0),('C114',0)))):
    for i,(r,rot) in enumerate(row): S(r,1.65+2.15*i,y,rot)
for y,row in((2.0,(('R106',180),('C119',0))),(.75,(('R105',180),('C123',0),('C122',0)))):   # 핀 17(VREF) 이 윗줄, 핀 16(FBN) 이 아랫줄: 서로 엇갈리지 않는다
    for i,(r,rot) in enumerate(row): S(r,3.78+2.15*min(i,1)+2.0*(i>1),y,rot)
S('C111',-9.35,2.91,270); S('FB101',-6.7,-.25); S('C116',-4.1,-.25,180); S('C110',-4.1,-2.45,270); S('Q1',-8.35,-3.2,270)
# 실드 캔은 선택 실장. 자리는 Masach MS206-10F(프레임)/-10C(덮개) 에 맞춘다: 벽 중심선 20.3 x 17.5(도면 값), 납땜 폭 1.0(권장 1.5, 자리가 모자라 줄임), 안쪽 높이 약 2.7
SHC=(10.0,14.45); SHI=(SHC[0]-9.65,SHC[1]-8.25,SHC[0]+9.65,SHC[1]+8.25); SHO=(SHC[0]-10.65,SHC[1]-9.25,SHC[0]+10.65,SHC[1]+9.25)
box+=[(*SHO,3),(*SHI,3)]
# ---- LC 필터와 +-5 V LDO
# U5(+)와 U6(-)은 핀 자리가 같으므로 두 열을 같은 모양으로 놓는다. 부품은 열 중심에서 +-DX 에 맞춘다.
# 거르기 전 전원은 왼쪽(스위칭 전원 쪽), 거른 전원은 오른쪽. 위에서 아래로 갈수록 조용하다(필터 - LDO - 앰프). -6V5 는 L3 으로 왼쪽 열 밑을 지난다(L2 GND 가 가린다)
DX=1.65
#          중심 x, 입력 47u, L, 필터 47u, 회전(전원 쪽 패드가 아래), 10u, NR, IC, 앞먹임, 위, 아래, 출력 10u 두 개
for cx,ci,l,cf,rot,cb,nr,u,ff,ra,rb,o1,o2 in((24.0,'C113','L3','C124',270,'C125','C129','U5','C126','R107','R108','C127','C128'),
                                            (30.6,'C121','L4','C130',90,'C131','C135','U6','C132','R109','R110','C133','C134')):
    P(ci,cx-DX,20.85,rot); P(cf,cx+DX,20.85,rot); P(l,cx,16.6,180); P(cb,cx-DX-.025,14.35,180); P(nr,cx+DX,14.35); P(u,cx+.025,10.35)
    P(ff,cx+2.75,10.25,180); P(ra,cx+2.75,9.0,180); P(rb,cx+2.75,7.75); P(o1,cx-DX-.025,6.1,180); P(o2,cx+DX,6.1)
T('POWER',36.9,13.0,1.2)
# ---- 이름
T('BARAM-DAC',13.848,-21.593,2.5); T('R1.0',27.691,-22.482,1.0)   # 사용자가 정한 자리(2026-12-26). DIGITAL, ANALOG 글자는 사용자가 지웠다
LOGO=(2.8,-15.5,17.0); LB=(LOGO[0],LOGO[1]-LOGO[2]*.232561,LOGO[0]+LOGO[2],LOGO[1])   # 바람 로고(baram-ecat-h6e 와 같은 그림): 왼쪽 위 모서리와 길이

def rotp(x,y,r):
    a=math.radians(r); c,s=round(math.cos(a)),round(math.sin(a)); return x*c-y*s,x*s+y*c
def geom(ref):
    p=PARTS[ref]; x,y,r=pos[ref]; r0=p['rot']; b=p['bb']; mm=.0254
    f=lambda px,py:(lambda q:(x+q[0],y+q[1]))(rotp((px-p['x'])*mm,(py-p['y'])*mm,r-r0))
    c=[f(b[a],b[d]) for a in('minX','maxX') for d in('minY','maxY')]
    bb=(min(q[0] for q in c),min(q[1] for q in c),max(q[0] for q in c),max(q[1] for q in c)); pads=[]
    for q in p['pads']:
        cx,cy=f(q['x'],q['y']); s=q['pad']
        if s[0]=='POLYGON': n=[v for v in s[1] if not isinstance(v,str)]; w,h=(max(n[0::2])-min(n[0::2]))*mm,(max(n[1::2])-min(n[1::2]))*mm; rr=r-r0
        else: w,h=s[1]*mm,s[2]*mm; rr=(q['r'] or 0)+r-r0
        if round(rr/90)%2: w,h=h,w
        pads.append((q['n'],cx,cy,w,h,q['net'],s[0]))
    return bb,pads
def tbb(t):
    s,x,y,sz,lw,r,_=t; w,h=tw(s,sz),sz+lw
    if r%180: w,h=h,w
    return x-w/2,y-h/2,x+w/2,y+h/2
ov=lambda a,b:(min(a[2],b[2])-max(a[0],b[0]),min(a[3],b[3])-max(a[1],b[1]))
# 핵심 거리(mm): 패드 중심 사이. 데이터시트의 "가깝게" 를 숫자로 본다
NEAR='''U4.1 L1.2 3.2; U4.24 D1.2 1.7; D1.1 C112.1 3; U4.13 L2.1 3.8; U4.13 D2.1 4; D2.2 C120.1 3; U4.5 C110.1 2.6; U4.6 C110.1 2.6; U4.4 C116.1 2.6; L1.1 C111.1 3
U4.22 R103.2 6.5; U4.22 R104.1 3.5; U4.16 R105.2 2; U4.16 R106.1 3; U4.17 C119.1 4; U4.18 C118.1 2.6; U4.21 C117.1 1.7; U4.15 C122.1 6
U5.8 C125.1 2.2; U5.1 C127.1 2.5; U5.6 C129.1 2.2; U5.2 R107.2 3.2; U6.8 C131.1 2.2; U6.1 C133.1 2.8; U6.6 C135.1 2.4; U6.2 R109.2 3.8
U7.1 C103.1 1.8; U7.5 C104.1 1.8; U8.1 C105.1 1.8; U8.5 C106.1 1.8; U9.1 C107.1 1.8; U9.5 C108.1 1.8
U1.1 C202.1 2.8; U1.64 C201.1 2.6; U1.36 C204.1 1.6; U1.13 C206.1 2; U1.33 R201.1 1.8; U1.5 X1.1 3.3; U1.6 X1.3 5.6; U1.62 R212.1 1.8
U2.4 C405.1 2.2; U2.5 C406.2 2; U2.6 C407.2 2.9; U2.9 C407.1 3.1; U2.7 C415.1 4.4; C415.1 C406.1 3.1; U2.9 C417.1 4.1; U2.31 C404.1 1.6; U2.10 C408.1 2.7; U2.11 C408.2 1.8; U2.26 C414.1 1.7; U2.26 C413.1 3.4; U2.25 C416.1 1.3; U2.24 C409.1 2.3; U2.21 C418.1 1.6; U2.20 C410.2 2.5; U2.18 C419.1 2
U2.37 R409.2 4; U2.37 R412.2 6; X2.3 R409.1 2; X3.3 R412.1 2.4; X2.4 C411.1 2.2; X3.4 C412.1 2
U10.2 C402.1 1.8; U10.3 C401.1 1.8; U11.7 C403.1 1.6; U2.34 R413.1 2; U2.38 R414.1 2
U3.2 C424.1 1.3; U3.4 C426.1 1.3; U2.16 R419.1 2.2; U2.14 R415.1 2.2; U3.10 R422.1 2.2; U3.6 R418.1 2.2
CN4.1 R424.2 2.4; CN4.1 R425.2 2.4; CN1.A5 R101.1 5.4; CN1.B5 R102.1 6; CN3.2 C302.1 2; CN3.8 Q2.3 3; K1.8 D3.2 5; K1.8 Q3.3 4
CN1.A4B9 F1.1 4; F1.2 C101.1 3; CN4.4 D4.1 2.2; CN4.3 D5.1 2.2; U13.8 C304.1 2.5; U13.1 R307.2 12'''
if __name__=='__main__':
    miss=sorted(set(PARTS)-set(pos)); print('배치',len(pos),'/',len(PARTS),'빠짐',miss)
    G={r:geom(r) for r in pos}; bad=len(miss); L=list(G); TOL=.05
    def E(*a):
        global bad; bad+=1; print(*a)
    for i,a in enumerate(L):
        for b in L[i+1:]:
            o=ov(G[a][0],G[b][0])
            if min(o)>-.098: E('간격 0.1 미만',a,b,[round(v,2) for v in o])
        x1,y1,x2,y2=G[a][0]
        if a not in('CN1','CN2','CN4') and (x1<-EX+.2 or x2>EX-.2 or y1<-EY+.2 or y2>EY-.2): E('외곽 밖',a,[round(v,2) for v in G[a][0]])
        for hx,hy in HOLES:
            if math.hypot(max(x1-hx,0,hx-x2),max(y1-hy,0,hy-y2))<HOLE_KEEP: E('구멍 간섭',a,(hx,hy))
        for n,cx,cy,w,h,_,_ in G[a][1]:
            if abs(cx)+w/2>EX-.3 or abs(cy)+h/2>EY-.3: E('패드-외곽 0.3 미만',a,n)
        for q in(SHO,):
            fr=[(q[0],q[1],q[2],SHI[1]),(q[0],SHI[3],q[2],q[3]),(q[0],q[1],SHI[0],q[3]),(SHI[2],q[1],q[2],q[3])]
            if any(min(ov(f,G[a][0]))>-.05 for f in fr): E('실드 프레임-부품',a)
    for k,z in(('테이프 자리',TAPE),('LCD 필름 길',FILM)):
        for q in z:
            for r in L:
                if min(ov(q,G[r][0]))>0: E(k+'-부품',r)
    under=[r for r in L if min(ov(LCD,G[r][0]))>0]; print('LCD 밑 부품',len(under),[r for r in under if r[0] in 'KLXSD' or r in('CN1','CN2','CN4')])
    d0=.9; y=-23.4
    def busy(b): return any(min(ov(b,G[r][0]))>-.1 for r in L) or any(min(ov(b,tbb(t)))>-.1 for t in txt) or min(ov(b,SHO))>-.1
    while y<EY-.6:   # 디지털·아날로그 경계 점선: 부품이 없는 곳에만
        if not busy((d0-.1,y-.1,d0+.1,y+1.0)): lin.append(([(d0,y),(d0,y+.9)],.2,3))
        y+=1.5
    def solid(x1,y1,x2,y2,cl=.12,least=.5):   # LCD 외곽선: 부품이 있는 곳에서만 끊는다
        n=round(max(abs(x2-x1),abs(y2-y1))/.1); pt=lambda k:(x1+(x2-x1)*k/n,y1+(y2-y1)*k/n); run=None
        for k in range(n+2):
            x,y=pt(min(k,n)); ok=k<=n and not any(min(ov((x-.1,y-.1,x+.1,y+.1),G[r][0]))>-cl for r in L)
            if ok and run is None: run=k
            if not ok and run is not None:
                if (k-1-run)*.1>=least: lin.append(([pt(run),pt(k-1)],.2,3))
                run=None
    for q in((0,1,2,1),(0,3,2,3),(0,1,0,3),(2,1,2,3)): solid(*(LCD[k] for k in q))
    for i,t in enumerate(txt):
        tb=tbb(t)
        if min(ov(tb,LCD))>-.3 and not(tb[0]>LCD[0]+.3 and tb[1]>LCD[1]+.3 and tb[2]<LCD[2]-.3 and tb[3]<LCD[3]-.3): E('글자가 LCD 선에 걸침',t[0])
        if tb[0]<-EX+.2 or tb[2]>EX-.2 or tb[1]<-EY+.2 or tb[3]>EY-.2: E('글자 외곽',t[0],[round(v,2) for v in tb])
        for r in L:
            o=ov(tb,G[r][0])
            if min(o)>TOL: E('글자-부품',t[0],r,[round(v,2) for v in o])
        for u in txt[i+1:]:
            if min(ov(tb,tbb(u)))>.02: E('글자-글자',t[0],u[0])
        for hx,hy in HOLES:
            if math.hypot(max(tb[0]-hx,0,hx-tb[2]),max(tb[1]-hy,0,hy-tb[3]))<HOLE_KEEP: E('구멍-글자',t[0])
    for k,b in[(r,G[r][0]) for r in L]+[(t[0],tbb(t)) for t in txt]:
        if min(ov(LB,b))>.02: E('로고 겹침',k)
    pd={(r,q[0]):q for r in L for q in G[r][1]}; far=0; n=0
    for it in NEAR.replace('\n',';').split(';'):
        a,b,m=it.split(); a,b=(pd[tuple(x.split('.'))] for x in(a,b)); d=math.hypot(a[1]-b[1],a[2]-b[2]); n+=1
        if a[5]!=b[5]: E('넷이 다름',it,a[5],b[5])
        if d>float(m): far+=1; print('멀다',it.strip(),'->',round(d,2))
    print('핵심 거리',n,'개, 기준 초과',far); print('문제',bad)
    mil=lambda v:round(v/.0254,4); xy=lambda x,y:dict(zip('xy',out(x,y)))
    json.dump(dict(parts={r:dict(**xy(x,y),rot=ro%360) for r,(x,y,ro) in pos.items()},
        texts=[dict(s=t,**xy(x,y),size=mil(sz),lw=mil(lw),rot=ro%360,layer=la) for t,x,y,sz,lw,ro,la in txt],
        boxes=[[*out(a,d),mil(c-a),mil(d-b),la] for a,b,c,d,la in box],lines=[[[v for p in pts for v in out(*p)],mil(lw),la] for pts,lw,la in lin],
        outline=[mil(W),mil(H),mil(2)],holes=[out(x,y) for x,y in HOLES],hole=[mil(HOLE_D),mil(HOLE_PAD)],
        logo=[*out(LOGO[0],LOGO[1]),mil(LOGO[2]),mil(LB[3]-LB[1]),0]),open(B+'place.json','w'),ensure_ascii=False)
    LP=[]   # 로고 윤곽(mil). 원본은 아래에서 위로 읽는 방향이라 시계 방향으로 90도 돌린다
    for path in json.load(open(os.path.dirname(B[:-1])+'/logo.json'))['src']:
        for sub in path.split('M')[1:]:
            v=[float(a) for a in sub.replace('L',' ').replace('Z',' ').split()]; v=[a for x,y in zip(v[0::2],v[1::2]) for a in(round(-10*y,3),round(-10*x,3))]; LP.append(v[:2]+['L']+v[2:])
    old=B+'pcb_applied.json'; old=json.load(open(old)) if os.path.exists(old) else {}
    t=open(os.path.dirname(os.path.abspath(__file__))+'/apply.tpl.js').read()
    for k,v in(('/*DATA*/',open(B+'place.json').read()),('/*OLD*/',json.dumps(old)),('/*LOGO*/',json.dumps(LP)),('/*OUT*/',B[:-1])): t=t.replace(k,v)
    open(B+'pcb_apply.js','w').write(t)
    from PIL import Image,ImageDraw,ImageFont
    Z=24; im=Image.new('RGB',(int((W+4)*Z)+40,int(H*Z)+40),(0,0,0)); d=ImageDraw.Draw(im); q=lambda x,y:((x+EX+1)*Z+20,(EY-y)*Z+20)
    r4=lambda b:[*q(b[0],b[3]),*q(b[2],b[1])]
    d.rounded_rectangle(r4((-EX,-EY,EX,EY)),radius=2*Z,outline=(160,0,160),width=2); ft=ImageFont.load_default(size=13)
    d.rectangle(r4(LCD),outline=(60,60,160))
    for q0 in FILM: d.rectangle(r4(q0),fill=(35,35,60))
    for q0 in TAPE: d.rectangle(r4(q0),outline=(150,90,40),width=2)
    for r in L:
        b,pads=G[r]; d.rectangle(r4(b),outline=(120,100,0))
        for n,cx,cy,w,h,net,sh in pads:
            (d.ellipse if sh=='ELLIPSE' else d.rectangle)(r4((cx-w/2,cy-h/2,cx+w/2,cy+h/2)),fill=(60,110,60) if net=='GND' else (200,40,40))
            if n in('1','A1B12'): d.ellipse(r4((cx-.12,cy-.12,cx+.12,cy+.12)),fill=(255,255,255))
        d.text(q((b[0]+b[2])/2,(b[1]+b[3])/2),r,fill=(0,220,220),anchor='mm',font=ft)
    for t in txt: d.rectangle(r4(tbb(t)),outline=(90,80,0)); d.text(q(t[1],t[2]),t[0],fill=(255,204,0),anchor='mm',font=ImageFont.load_default(size=int(t[3]*Z*.9)))
    for pts,lw,la in lin: d.line([v for p in pts for v in q(*p)],fill=(255,204,0),width=max(2,int(lw*Z)))
    for b in box: d.rectangle(r4(b),outline=(255,204,0),width=2)
    for x,y in HOLES: d.ellipse(r4((x-2.7,y-2.7,x+2.7,y+2.7)),outline=(120,120,120),width=int(1.1*Z))
    from PIL import ImageChops
    m=Image.new('1',im.size); xs=[v for a in LP for v in(a[0],*a[3::2])]; ys=[v for a in LP for v in(a[1],*a[4::2])]; k=LOGO[2]/(max(xs)-min(xs))
    for a in LP:
        c=[a[0],a[1],*a[3:]]; o=Image.new('1',im.size); ImageDraw.Draw(o).polygon([q(LOGO[0]+(x-min(xs))*k,LOGO[1]-(max(ys)-y)*k) for x,y in zip(c[0::2],c[1::2])],fill=1); m=ImageChops.logical_xor(m,o)
    im.paste((255,204,0),(0,0),m); d.rectangle(r4(LB),outline=(90,80,0))
    print('로고 비율',round((max(ys)-min(ys))/(max(xs)-min(xs)),4))
    im.save(B+'place.png')
