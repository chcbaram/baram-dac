// 실드 캔 납땜 띠: 윗면 솔더마스크를 0.8 mm 폭으로 연다. 동박은 GND_TOP 면. 실크 테두리(폭 0.15)를 피해 띠 1.0 에서 0.1 씩 안쪽. 여러 번 실행해도 하나만 남는다
const PCB='afcc928c4e5ec9b8',U=v=>v/.0254,X=x=>U(x+40),Y=y=>U(y-24),MASK=5;
const tab=await eda.dmt_EditorControl.openDocument(PCB);await eda.dmt_EditorControl.activateDocument(tab);await new Promise(r=>setTimeout(r,800));
if((await eda.dmt_SelectControl.getCurrentDocumentInfo()).uuid!==PCB)return {abort:'PCB 가 활성 문서가 아님'};
const R=[[-.55,5.3,20.55,6.1],[-.55,22.8,20.55,23.55],[-.55,6.1,.25,22.8],[19.75,6.1,20.55,22.8]],o={made:0,err:[]};
const all=async()=>(await eda.pcb_PrimitiveFill.getAll()).filter(f=>f.getState_Layer()===MASK),old=await all();o.old=old.length;if(old.length>=4)return {...o,skip:'이미 있음'};
for(const [a,b,c,d] of R){try{const g=eda.pcb_MathPolygon.createPolygon([X(a),Y(b),'L',X(c),Y(b),X(c),Y(d),X(a),Y(d),X(a),Y(b)]);const f=await eda.pcb_PrimitiveFill.create(MASK,g,undefined,undefined,0,false);if(f)o.made++;else o.err.push('없음')}catch(e){o.err.push(String(e.message||e).slice(0,120))}}
o.now=(await all()).map(f=>[f.getState_Layer(),f.getState_Net&&f.getState_Net(),JSON.stringify(f.getState_ComplexPolygon().getSource()).slice(0,120)]);o.save=await eda.pcb_Document.save();return o;
