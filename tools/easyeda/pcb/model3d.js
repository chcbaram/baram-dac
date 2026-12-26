// 라이브러리에 3D 모델이 연결돼 있지 않은 부품에 모델을 넣는다(회로도와 PCB 양쪽). 보기용이고 회로·풋프린트·BOM 은 바뀌지 않는다
// U5 TPS7A4901, U6 TPS7A3001: 같은 HVSSOP-8 을 쓰는 다른 TI 부품과 같은 모델·크기 값
const S=ms=>new Promise(r=>setTimeout(r,ms));const PCB='afcc928c4e5ec9b8',POWER='588e7ab44b6ba5b7';
const M={'3D Model':'2bda972cc386400c9e5da35e246e1aed|0819f05c4eef4c71ace90d822a990e87','3D Model Title':'HVSSOP-8_L3.0-W3.0-P0.65-LS4.9-BL-EP','3D Model Transform':'118.11,192.913,0,0,0,0,0,0,0'};
const REF=['U5','U6'],o={};
async function go(id){let t;for(let i=0;i<20&&!t;i++){try{t=await eda.dmt_EditorControl.openDocument(id)}catch(e){}if(!t)await S(500)}await eda.dmt_EditorControl.activateDocument(t);await eda.dmt_EditorControl.waitForDocumentReady(t,30000);await S(1500);return (await eda.dmt_SelectControl.getCurrentDocumentInfo()).uuid===id}
for(const [k,id,api,doc] of [['sch',POWER,eda.sch_PrimitiveComponent,eda.sch_Document],['pcb',PCB,eda.pcb_PrimitiveComponent,eda.pcb_Document]]){
 if(!await go(id))return {abort:k,o};
 o[k]=[];for(const c of await api.getAll()){const r=c.getState_Designator?.();if(!REF.includes(r))continue;
  const p={...c.getState_OtherProperty()};if(Object.keys(M).every(x=>p[x]===M[x])){o[k].push(r+' 그대로');continue}
  await api.modify(c.getState_PrimitiveId(),{otherProperty:{...p,...M}});o[k].push(r+' 넣음')}
 await S(500);await doc.save();await S(500);
 o[k+'_확인']=(await api.getAll()).filter(c=>REF.includes(c.getState_Designator?.())).map(c=>[c.getState_Designator(),c.getState_OtherProperty()['3D Model Title'],Object.keys(c.getState_OtherProperty()).length])}
return o;
