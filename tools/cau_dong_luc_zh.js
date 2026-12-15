/* Câu động lực chữ Hán (slide Tạm biệt) bằng phông Ma Shan Zheng (đỏ, dễ đọc hơn 志莽行书 — cô góp ý 15/12/2026).
   Chuẩn bị: cd <thư mục phông> && npm pack @fontsource/ma-shan-zheng@5.2.5 && mkdir msz && tar xzf fontsource-ma-shan-zheng-5.2.5.tgz -C msz
   Chạy: node tools/cau_dong_luc_zh.js <thư mục phông> "<câu>" <ra.png>  → cắt sát, lưu webp vào media/N/cau-dong-luc.webp */
const {chromium}=require('playwright'); const fs=require('fs'); const path=require('path');
(async()=>{const [dir,t,out]=process.argv.slice(2);
 const html=path.join(dir,'zh.html');
 fs.writeFileSync(html,`<html><head><meta charset=utf-8><link rel=stylesheet href="msz/package/index.css"><style>body{margin:0;background:transparent}span{font-family:'Ma Shan Zheng';font-size:110px;color:#a32422;white-space:nowrap;display:inline-block;padding:6px 14px}</style></head><body><span id=s></span></body></html>`);
 const b=await chromium.launch();const p=await b.newPage(); await p.goto('file://'+path.resolve(html));
 await p.evaluate(t=>document.getElementById('s').textContent=t,t); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(800);
 await (await p.$('#s')).screenshot({path:out,omitBackground:true}); await b.close();})();
