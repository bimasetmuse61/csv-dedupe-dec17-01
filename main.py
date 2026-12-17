import os

ENTRY = """import{readdirSync,readFileSync,writeFileSync,mkdirSync}from'node:fs';
// split('\\n') keeps '\\r': CRLF rows round-trip unchanged.
const name=readdirSync('/input').find(f=>f.endsWith('.in'));
const rows=readFileSync('/input/'+name,'utf8').split('\\n');
if(rows.at(-1)==='')rows.pop();// final-newline artifact
if(rows.at(-1)==='')rows.pop();// ignore one trailing empty line
const out=rows.slice(0,1),seen=new Set();// header once, not a data row
for(let i=1;i<rows.length;i++)
 if(seen.add(rows[i]).size===out.length)out.push(rows[i]);// new: one lookup
mkdirSync('/output',{recursive:true});
writeFileSync('/output/'+name.slice(0,-3)+'.out',out.length?out.join('\\n')+'\\n':'');
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
