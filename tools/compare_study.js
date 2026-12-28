// 学習アプリどうしで、共通の部品に違いがないかを比べる。
// 使い方：node tools/compare_study.js ../choshuho-src ../boki-src
// 片方だけにあるものは、科目に合わせた部品なので出さない。両方にあって中身が違うものだけを出す。
'use strict';
const fs = require('fs'), path = require('path');
const dirs = process.argv.slice(2);
if(dirs.length !== 2){ console.log('比べるアプリのフォルダを2つ指定してください'); process.exit(2); }
const read = (d, f) => { const p = path.join(d, f); return fs.existsSync(p) ? fs.readFileSync(p, 'utf8') : null; };
const key = d => ((read(d, 'site/app.js') || '').match(/\b(?:KEY|APP) = '(\w+)'/) || [])[1];
const keys = dirs.map(key), out = [];
if(keys.includes(undefined)){ console.log('app.js から、アプリの名前（KEY か APP）を読み取れません'); process.exit(2); }

// 1. 同じはずのファイル（アプリの名前の違いだけは、ないものとして比べる）
for(const f of ['site/den.js', 'site/ans.js', 'site/ans.css', 'site/toc.js', 'site/clk.js', 'site/exam.js', 'site/pace.js', '.claude/skills/verify/pace.js', 'site/sw.js', 'tools/ver.js']){
  const [a, b] = dirs.map((d, i) => { const t = read(d, f); return t && t.split(keys[i]).join('APP'); });
  if(a == null || b == null) out.push(`${f}：片方にない`); else if(a !== b) out.push(`${f}：中身が違う`);
}
// 2. CSS。同じ場所（@media と、名前）の決まりが違うものを出す
const rules = css => {
  const m = new Map(), t = css.replace(/\/\*[\s\S]*?\*\//g, ''); let at = '', buf = '', name = null;
  for(const c of t){
    if(c === '{'){ if(/^\s*@media/.test(buf)) at = buf.trim(); else name = buf.trim(); buf = ''; }
    else if(c === '}'){ if(name != null){ for(const n of name.split(/,(?![^(\[]*[)\]])/)){ const k = `${at} ${n.trim()}`.trim(); m.set(k, [...(m.get(k) || []), ...buf.split(';').map(x => x.trim()).filter(Boolean)]); } name = null; } else at = ''; buf = ''; }
    else buf += c;
  }
  return m;
};
const [x, y] = dirs.map(d => rules(read(d, 'site/app.css') || ''));
for(const [k, v] of x) if(y.has(k)){ const w = y.get(k), only = (l, o) => l.filter(z => !o.includes(z) && !(z.startsWith('--') && !o.some(u => u.split(':')[0] === z.split(':')[0]))), p = only(v, w), q = only(w, v);   // 片方だけで使う色（--名前）は、違いに数えない
  if(p.length || q.length) out.push(`app.css ${k}：${keys[0]}［${p.join('; ')}］ ${keys[1]}［${q.join('; ')}］`); }

console.log(out.length ? `違い ${out.length}件\n${out.join('\n')}` : '共通の部品に、違いはありません'); process.exit(out.length ? 1 : 0);
