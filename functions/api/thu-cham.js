// TẠM: thử chất lượng chấm bằng câu cố định, xoá sau khi thử xong
import{cham}from'./cham-cau.js';
const C=[['妈妈','mẹ','我妈妈是老师。'],['米饭','cơm','我吃米饭在学校。'],['喜欢','thích','我很喜欢学汉语'],['书','sách','我有三个书。'],['认识','quen biết','我认识他很高兴。'],['老师','giáo viên','他是我们老师。'],['比','so với','今天比昨天很冷。'],['苹果','quả táo','苹果吃我。'],['见面','gặp mặt','我明天见面朋友。'],['漂亮','đẹp','她是漂亮。'],['再见','tạm biệt','老师再见'],['睡觉','ngủ','我昨天睡觉了八个小时。'],['了','trợ từ','我昨天去了北京。'],['二','hai','我有二个哥哥。'],['咖啡','cà phê','你想喝咖啡还是茶？'],['便宜','rẻ','这件衣服又便宜又好看。']];
export async function onRequestGet({request,env}){const i=+new URL(request.url).searchParams.get('i')||0;if(!env.AI)return new Response('chua co AI');const t=Date.now();
 const kq=await Promise.all(C.slice(i,i+8).map(async([tu,nghia,cau])=>({cau,...(await cham(env,{tu,nghia,cau})||{loi:1})})));return new Response(JSON.stringify({ms:Date.now()-t,kq},null,1),{headers:{'content-type':'text/plain; charset=utf-8','cache-control':'public, max-age=3600'}})}
