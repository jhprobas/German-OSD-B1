#!/bin/sh
cd "$(dirname "$0")" && python3 - <<'P'
s=open('index.src.html',encoding='utf-8').read()
d=open('data.json',encoding='utf-8').read();k=open('dict.json',encoding='utf-8').read();x=open('extra.json',encoding='utf-8').read();e=open('ex.json',encoding='utf-8').read();r=open('renames.json',encoding='utf-8').read()
f=lambda x:x.replace('</','<\\/')
open('../index.html','w',encoding='utf-8').write(s.replace('<!--DATA-->','<script>window.__D='+f(d)+';window.__K='+f(k)+';window.__X='+f(x)+';window.__E='+f(e)+';window.__R='+f(r)+';</script>'))
P
