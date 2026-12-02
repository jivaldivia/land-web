const fs=require('fs');const s=fs.readFileSync('/home/claude/landsite/index.html','utf8');
function lit(name){const i=s.indexOf('const '+name+'=');if(i<0)throw name;let j=i+('const '+name+'=').length;const open=s[j],close=open==='['?']':'}';let d=0,k=j,q=null;
for(;k<s.length;k++){const c=s[k];if(q){if(c==='\\'){k++;continue}if(c===q)q=null;continue}if(c==="'"||c==='"'||c==='`'){q=c;continue}if(c===open)d++;else if(c===close){d--;if(!d)break}}
return Function('return '+s.slice(j,k+1))()}
const out={};
for(const n of ['S','C','P','GEN','TEAM','SAT','CL','MT','EX','KW','ORDER'])out[n]=lit(n);
out.KW=out.KW.map(([re,i])=>({regex:re.source,flags:re.flags,respuesta:i}));
fs.writeFileSync('raw.json',JSON.stringify(out,null,1));console.log(Object.keys(out).map(k=>k+':'+(out[k].length||Object.keys(out[k]).length)).join(' '))
