// PCB 문서를 만들고 DAC 보드에 넣는다(한 번만 실행). 돌려준 uuid 를 ids.json 의 pcb 에 적는다
const o={};o.proj=await eda.dmt_Project.getCurrentProjectInfo();o.pages=(await eda.dmt_Schematic.getAllSchematicPagesInfo()).map(p=>[p.name,p.uuid]);
const have=await eda.dmt_Pcb.getAllPcbsInfo();if(have.length)return {already:have};
const id=await eda.dmt_Pcb.createPcb('DAC');await eda.dmt_Project.waitForReady();await new Promise(r=>setTimeout(r,2000));
o.rename=await eda.dmt_Pcb.modifyPcbName(id,'PCB-DAC');await eda.dmt_Project.waitForReady();await new Promise(r=>setTimeout(r,1500));
o.pcb=await eda.dmt_Pcb.getPcbInfo(id);o.boards=await eda.dmt_Board.getAllBoardsInfo();return JSON.parse(JSON.stringify(o,(k,v)=>k==='data'?undefined:v));
