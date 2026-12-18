import { chromium } from "playwright-core";
import { readFileSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
const path=resolve(process.argv[2]);
const papers=JSON.parse(readFileSync(path+'/papers.json'));
const browser=await chromium.launch({executablePath:process.env.CHROME_PATH||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--disable-background-networking','--disable-gpu','--no-first-run']});
const base='https://stevehou.com/work/game-theory/2026-12-18';
const assets='https://stevehou.com/work/game-theory-files/2026-12-18';
try {
const page=await browser.newPage({viewport:{width:635,height:972}});
await page.route('**/*',r=>r.abort());
for(const [i,p] of papers.entries()){
 const {slug,title,game,evidence,html}=p;
 const no=String(i+1).padStart(2,'0');
 const pdf=path+'/files/'+slug+'.pdf';
 const body=html.replaceAll('href="/','href="https://stevehou.com/');
 await page.setContent(`<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>${title}</title><style>
 *{box-sizing:border-box}
 body{margin:0;color:#201a20;font:11pt/1.42 Georgia,"Times New Roman",serif;overflow-wrap:anywhere;font-variant-numeric:lining-nums}
 header{margin:3mm 0 7mm;break-inside:avoid;break-after:avoid;border-top:1.6pt solid #b94623;padding-top:3.5mm}
 .meta,small,footer{font:9pt/1.55 Arial,sans-serif;color:#694e45}
 .meta{display:flex;justify-content:space-between;color:#a63718;letter-spacing:.08em;text-transform:uppercase;font-weight:600}
 h1,h2,h3,h4{font:600 15pt/1.21 Arial,sans-serif;letter-spacing:-.028em;break-after:avoid;break-inside:avoid;text-wrap:balance;margin:5mm 0 2mm}
 h1{font:normal 27pt/1.1 Georgia,serif;letter-spacing:-.035em;margin:7mm 0 3mm}h3{font-size:12pt}
 p{margin:0 0 2.9mm;orphans:2;widows:2}p:has(+ pre){break-after:avoid}
 ul,ol{padding-left:1.3em}li{margin:1.6mm 0;orphans:2;widows:2}
 a{color:#873416;text-decoration:underline;text-underline-offset:2px;text-decoration-color:#deb3a4}
 pre{white-space:pre-wrap;break-inside:avoid;padding:2.8mm 3mm;background:#fcf4ed;border-left:1.4pt solid #c95e39;line-height:1.26;overflow-wrap:anywhere}
 code{font:8.8pt/1.42 Menlo,monospace;letter-spacing:-.025em}
 table{border-collapse:collapse;width:100%;font:9.6pt/1.38 Arial,sans-serif;margin:4mm 0 5mm;break-inside:avoid}th,td{text-align:left;padding:1.65mm;border-bottom:.5pt solid #d9c8bf}th{background:#fbf2eb}tr{break-inside:avoid}blockquote{margin:.7em 1.3em;font-style:italic}
 body > :nth-last-child(2){break-after:avoid}footer{break-before:avoid;border-top:1px solid #c8b3a8;margin:4mm 0 0;padding-top:2mm;break-inside:avoid}
 math{font-size:1.02em}
 </style>
 <header><div class="meta"><span>Game Theory Suite &nbsp; / &nbsp; ${no}</span><span>${evidence}</span></div>
 <h1>${title}</h1><small>Steven Hou &nbsp; · &nbsp; December 18, 2026 &nbsp; · &nbsp; Research preprint v1.1</small></header>
 ${body}
 <footer><a href="${base}/${slug}">Web edition</a> &nbsp; · &nbsp; <a href="${assets}/${slug}.zip">Code and data</a> &nbsp; · &nbsp; <a href="https://github.com/Steve8323/${p.repo}/tree/main/${slug}">GitHub</a> &nbsp; · &nbsp; <a href="${base}#methods">Research process</a> &nbsp; · &nbsp; <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a><br>Developed with AI assistance. Internal verification only. Publication priority has not been established.</footer></html>`);
 const overflow=await page.evaluate(()=>[...document.querySelectorAll("body *")].filter(e=>e.clientWidth>0&&e.scrollWidth>e.clientWidth+2).map(e=>e.tagName));
 if(overflow.length)throw new Error(slug+" print overflow "+overflow);
 const buffer=await page.pdf({path:pdf,format:'A4',displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:`<div style="margin:0 21mm;width:100%;display:flex;justify-content:space-between;font:10px Arial;color:#79645d"><span>STEVEN HOU &nbsp; / &nbsp; ${game.toUpperCase()}</span><span class="pageNumber"></span></div>`,margin:{top:'19mm',bottom:'21mm',left:'21mm',right:'21mm'},printBackground:true,tagged:true,outline:true});
 p.pages=(buffer.toString('latin1').match(/\/Type\s*\/Page\b/g)||[]).length;
 console.log(slug,p.pages,buffer.length);
}
writeFileSync(path+'/papers.json',JSON.stringify(papers,null,2)+'\n');
}finally {await browser.close()}
