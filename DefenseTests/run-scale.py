from pathlib import Path
import os
import subprocess
import tempfile

folder = Path(__file__).resolve().parent
source = (folder.parent / 'main.cpp').read_text(encoding='utf-8')
core, marker, _ = source.partition('// Общие константы и GUI')
if not marker or 'class Life {' not in core:
    raise SystemExit('Cannot locate Life in main.cpp')
with tempfile.TemporaryDirectory(prefix='life-scale-') as temp:
    scratch = Path(temp)
    (scratch / 'project_core.hpp').write_text(core.replace('#include <SFML/Graphics.hpp>', ''), encoding='utf-8')
    program = scratch / 'scale'
    subprocess.run([os.getenv('CXX', 'c++'), '-std=c++17', '-O3', '-I', temp,
                    str(folder / 'scale.cpp'), '-o', str(program)], check=True)
    output = subprocess.check_output([str(program)], text=True)
(folder / 'scale-results.csv').write_text(output, encoding='utf-8')
print(output, end='')

import csv
import json
from io import StringIO

rows = [[int(x) for x in r[:4]]+[float(x) for x in r[4:]]
        for r in list(csv.reader(StringIO(output)))[1:]]
page = """<!doctype html><html lang="ru"><meta charset="utf-8"><title>Влияние размера поля</title>
<style>body{font:17px system-ui;color:#171717;max-width:900px;margin:35px auto;padding:0 22px} button{font:inherit;padding:8px;margin:4px} svg{width:100%} td,th{text-align:right;padding:8px 14px} p{line-height:1.5}</style>
<h1>Как площадь поля влияет на время шага</h1>
<p>Одинаковые наборы глайдеров на полях разной площади. По 100 замеров на сценарий после прогрева. Оба алгоритма собраны с −O3, состояния совпали во всех проверках.</p>
<div id="sizes"></div><p>Время шага, мс · <strong style="color:#08775c">Life</strong> · <strong>Полная матрица</strong></p>
<svg id="graph" viewBox="0 0 760 280" role="img" aria-label="График времени одного поколения"></svg>
<table><thead><tr><th>Живых клеток</th><th>Life, мс</th><th>Матрица, мс</th><th>Матрица / Life</th></tr></thead><tbody id="body"></tbody></table>
<p>Матрица вычисляет состояния. Life также обновляет возраст. Поля больше 120 × 75 относятся к отдельному эксперименту по масштабированию.</p>
<script>
const rows=__ROWS__, $=id=>document.getElementById(id);
const fmt=(n,d=3)=>n.toFixed(d).replace('.',',');
function show(width){
  const r=rows.filter(v=>v[0]===width), cap=Math.max(...r.flatMap(v=>v.slice(4,6)))*1.1;
  [...$('sizes').children].forEach(b=>b.setAttribute('aria-pressed',Number(b.dataset.width)===width));
  $('body').innerHTML=r.map(v=>`<tr><td>${v[2]}</td><td>${fmt(v[4])}</td><td>${fmt(v[5])}</td><td>${fmt(v[6],2)}×</td></tr>`).join('');
  const x=i=>95+200*i, y=v=>235-198*v/cap;
  let svg='';
  for(let i=0;i<=4;i++){const v=i*cap/4;svg+=`<line x1="80" x2="715" y1="${y(v)}" y2="${y(v)}" stroke="#ddd"/><text x="74" y="${y(v)+4}" text-anchor="end">${fmt(v)}</text>`}
  for(const [c,color] of [[4,'#08775c'],[5,'#171717']]){
    svg+=`<polyline points="${r.map((v,i)=>[x(i),y(v[c])].join(',')).join(' ')}" stroke="${color}" stroke-width="3" fill="none"/>`;
    svg+=r.map((v,i)=>`<circle cx="${x(i)}" cy="${y(v[c])}" r="5" fill="${color}"/>`).join('');
  }
  svg+=r.map((v,i)=>`<text x="${x(i)}" y="260" text-anchor="middle">${v[2]}</text>`).join('');
  $('graph').innerHTML=svg;
}
for(const r of rows.filter(x=>x[2]===50)){
  const b=document.createElement('button');
  b.textContent=r[0]+' × '+r[1]; b.dataset.width=r[0]; b.onclick=()=>show(r[0]); $('sizes').append(b);
}
show(960);
</script></html>"""
(folder / 'scale-results.html').write_text(page.replace('__ROWS__', json.dumps(rows)), encoding='utf-8')
