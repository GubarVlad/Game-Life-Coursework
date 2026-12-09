#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import tempfile
from datetime import datetime

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description='Проверка ядра «Игры Жизнь» и сравнение с матрицей')
parser.add_argument('--samples', type=int, default=1000, choices=range(1, 10001), metavar='1–10000')
parser.add_argument('--output', type=Path, default=HERE / 'results.html')
parser.add_argument('--optimization', choices=('O0', 'O3'), default='O3')
parser.add_argument('--layout', choices=('uniform', 'clustered', 'patterns'), default='uniform')
parser.add_argument('--matrix', choices=('bool', 'age'), default='bool',
                    help='bool: двумерная матрица состояний; age: матрица с обновлением возраста')
options = parser.parse_args()

source = (HERE.parent / 'main.cpp').read_bytes()
pre, separator, _ = source.decode('utf-8').partition('// Общие константы и GUI')
if not separator or 'class Life {' not in pre:
    raise SystemExit('Не удалось найти границу ядра в main.cpp.')
core = pre.replace('#include <SFML/Graphics.hpp>', '')
cxx = os.environ.get('CXX', 'c++')
with tempfile.TemporaryDirectory(prefix='life-bench-') as directory:
    root = Path(directory)
    (root / 'project_core.hpp').write_text(core, encoding='utf-8')
    compiler = subprocess.check_output([cxx, '--version'], text=True).splitlines()[0]
    subprocess.run([cxx, '-std=c++17', '-'+options.optimization, '-I', directory,
                    str(HERE / 'benchmark.cpp'), '-o', str(root / 'benchmark')], check=True)
    stdout = subprocess.check_output([str(root / 'benchmark'), directory, str(options.samples), options.layout, options.matrix], text=True)

results = dict(tests=[], measurements=[], frames=[], samples=options.samples,
               source=hashlib.sha256(source).hexdigest(), machine=platform.platform(),
               compiler=compiler, optimization=options.optimization, layout=options.layout, matrix=options.matrix, generated=datetime.now().astimezone().isoformat(timespec='seconds'))
for line in stdout.splitlines():
    kind, *values = line.split('\t')
    if kind == 'test':
        results['tests'].append([values[0], values[1] == '1'])
    elif kind == 'bench':
        n, sparse, dense, match = values
        results['measurements'].append([int(n), float(sparse), float(dense), match == '1'])
    elif kind == 'frame':
        results['frames'].append([int(values[0]), [list(map(int, cell.split(':'))) for cell in values[1:]]])
payload = json.dumps(results, ensure_ascii=False).replace('<', '\\u003c')
options.output.resolve().write_text((HERE / 'template.html').read_text(encoding='utf-8').replace('__RESULTS__', payload), encoding='utf-8')
options.output.with_suffix('.json').write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8')
passed = all(ok for _, ok in results['tests']) and all(r[-1] for r in results['measurements'])
print(f"{'Проверки ядра пройдены' if passed else 'Есть расхождения'}. Отчёт: {options.output.resolve()}")
raise SystemExit(0 if passed else 1)
