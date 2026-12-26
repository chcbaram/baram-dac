"""빈 .eprj3 프로젝트를 만든다(한 번만 실행). 도면 틀 BARAM_A3_2 는 baram-hpm-jtag 의 회로도에서 가져온다.
PCB 문서는 EasyEDA 에서 setup/new_pcb.js 로 만든다. 이미 회로도 파일이 있으면 아무것도 하지 않는다."""
import copy,json,os,secrets,sys,time
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..'); P=R+'/hardware/BARAM-DAC'
SRC=os.path.abspath(R+'/../baram-hpm-jtag/hardware/BARAM-HPM-JTAG'); PAGES=['POWER','MCU','UI','AUDIO']; SCH='SCH-DAC'; BOARD='DAC'
if os.path.exists(f'{P}/BARAM-DAC.eprj3'): sys.exit('이미 있음: '+P)
hx=lambda:secrets.token_hex(8)
def load(f):
    docs=[]
    for l in open(f,encoding='utf-8'):
        if not l.strip(): continue
        a,b=l.rstrip('\n').split('||',1); b=b[:-1] if b.endswith('|') else b; a=json.loads(a); b=json.loads(b) if b.strip() else None
        if a['type']=='DOCHEAD': docs.append([])
        docs[-1].append((a,b))
    return docs
J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
D=load(SRC+'/sch/SCH-HPM-JTAG/CONNECTOR.esch2'); title=lambda d:next((b.get('title') for a,b in d if a['type']=='META' and b),None)
lib=[d for d in D if d[0][1]['docType']!='SCH_PAGE' and (title(d)=='BARAM_A3_2' or d[0][1]['docType']=='BLOB')]; assert len(lib)==3,[title(d) for d in lib]
page=[d for d in D if d[0][1]['docType']=='SCH_PAGE'][0]
sid=next(a['id'] for a,b in page if b and a['type']=='COMPONENT' and '"BARAM_A3_2"' in (b['attrs'].get('DeviceName') or ''))   # partId 는 넷포트와 같아서 이름으로 찾는다
now=int(time.time()*1000); su,bu=hx(),hx(); sheets={}
os.makedirs(f'{P}/sch/{SCH}',exist_ok=True)
for z,name in enumerate(PAGES,1):
    u,cid,t=hx(),hx(),10; rows=[]
    for a,b in page:
        if not b or not(a.get('id')==sid or b.get('parentId')==sid): continue
        a,b=dict(a),copy.deepcopy(b); t+=1; a['ticket']=t
        if a['type']=='COMPONENT': a['id']=cid
        else:
            a['id']=hx(); b['parentId']=cid; k=b['key']
            v={'@Project Name':'BARAM-DAC','@Page Count':str(len(PAGES)),'@Page No':str(z),'@Schematic Name':SCH,'@Page Name':name,'@Create Date':time.strftime('%Y-%m-%d'),'@Update Date':time.strftime('%Y-%m-%d')}
            if k in v: b['value']=v[k]
        rows.append((a,b))
    head=copy.deepcopy(page[0]); head[0]['ticket']=t+2; head[1].update(uuid=u,updateTime=now,version=str(now))
    out=[x for d in lib for x in d]+[head,({"type":"META","ticket":t+1,"id":"META"},{"title":name,"schematic":su,"source":"","zIndex":z})]+rows
    open(f'{P}/sch/{SCH}/{name}.esch2','w',encoding='utf-8').write('\n'.join(J(a)+'||'+(J(b) if b is not None else '')+'|' for a,b in out)+'\n')
    sheets[u]=dict(uuid=u,title=name,schematic_uuid=su,zIndex=z,source='',version=str(now),updateTime=now)
cfg=open(SRC+'/sch/SCH-HPM-JTAG/SCH-HPM-JTAG.ecfg',encoding='utf-8').read().replace('73585ca9d7b42202',su).replace('c9c4146f2d9b5123',bu).replace('SCH-HPM-JTAG',SCH)
open(f'{P}/sch/{SCH}/{SCH}.ecfg','w',encoding='utf-8').write(cfg)
e=json.load(open(SRC+'/BARAM-HPM-JTAG.eprj3')); ts=time.strftime('%Y-%m-%d %H:%M:%S')
e.update(name='BARAM-DAC',content='AT32F405 + CS43198 + OPA1622 USB DAC / headphone amplifier',created_at=ts,updated_at=ts)
sheetdev=next(d[0][1]['uuid'] for d in lib if d[0][1]['docType']=='DEVICE'); e['default_sheet']=sheetdev; e['config']['defaultSheet']=sheetdev
e['profile'].update(boards={bu:dict(uuid=bu,title=BOARD,zIndex=1)},schematics={su:dict(uuid=su,name=SCH,board=bu,source='',version=str(now),updateTime=now)},sheets=sheets,pcbs={})
json.dump(e,open(f'{P}/BARAM-DAC.eprj3','w'),indent=2,ensure_ascii=False)
json.dump({'pages':{s['title']:s['uuid'] for s in sheets.values()},'sch':su,'board':bu},open(R+'/tools/easyeda/ids.json','w'),indent=1)
print(open(R+'/tools/easyeda/ids.json').read())
