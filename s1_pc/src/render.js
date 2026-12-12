const fs=require('fs');
const { chromium } = require('playwright');
const S=process.env.FONT_ROOT||'.';  // 目录下需有 fonts/serif/package 与 fonts/sans/package（@fontsource 包）
const src=__dirname+'/S1_PC_question_types.html';
const out=process.argv[2]||__dirname+'/../S1_PC_question_types.pdf';
let s=fs.readFileSync(src,'utf8');
const local=[['serif','400'],['serif','700'],['sans','500'],['sans','700']].map(([d,w])=>`<link rel="stylesheet" href="file://${S}/fonts/${d}/package/${w}.css">`).join('');
s=s.replace(/<!-- FONTS -->[\s\S]*?<!-- \/FONTS -->/, local);
const tmp=require('os').tmpdir()+'/s1pc_render_tmp.html';
fs.writeFileSync(tmp,s);
(async()=>{
  const b=await chromium.launch();
  const pg=await b.newPage();
  await pg.goto('file://'+tmp,{waitUntil:'networkidle'});
  await pg.evaluate(()=>document.fonts.ready);
  await pg.waitForTimeout(1500);
  await pg.pdf({path:out,format:'A4',printBackground:true,preferCSSPageSize:true,
    displayHeaderFooter:true,headerTemplate:'<span></span>',
    footerTemplate:'<div style="width:100%;text-align:center;font-size:8pt;color:#888;"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
    margin:{top:'17mm',bottom:'18mm',left:'17mm',right:'17mm'}});
  await b.close();
  console.log('ok',out);
})();
