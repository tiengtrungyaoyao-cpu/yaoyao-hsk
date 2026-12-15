// Dòng tiếng Việt của câu động lực (Dancing Script): node tools/cau_dong_luc_vi.js <thư mục fonts @fontsource> "<câu>" <ra.png>
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const F=process.argv[2]+'/ds/package/files/';
const b64=f=>fs.readFileSync(F+f).toString('base64');
const html=`<html><head><style>@font-face{font-family:Q;src:url(data:font/woff2;base64,${b64('dancing-script-vietnamese-500-normal.woff2')});unicode-range:U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB}@font-face{font-family:Q;src:url(data:font/woff2;base64,${b64('dancing-script-latin-500-normal.woff2')})}body{margin:0;background:transparent}span{font-family:Q;font-size:68px;color:#5a3d1c;white-space:nowrap;display:inline-block;padding:6px 10px}</style></head><body><span id=s>${process.argv[3]}</span></body></html>`;
const b=await chromium.launch();const p=await b.newPage();await p.setContent(html);await p.waitForTimeout(800);
await (await p.$('#s')).screenshot({path:process.argv[4],omitBackground:true});await b.close();})();
