// 学習アプリどうしで、同じはずのファイルに違いがないかを比べる。決まりは STUDY.md「1-9. 同じファイルを使うもの」。
// 使い方：node tools/compare_study.js ../boki-src ../choshuho-src          違いを出す
//         node tools/compare_study.js ../boki-src ../choshuho-src --copy   左のアプリのファイルを、右へ写す（写した後は、右のアプリの検査を通す）
// 共通型どうし（site/mk.js があるもの）は、画面と動きのファイルも比べる。そうでなければ、見た目（app.css）は、両方にある決まりの違いだけを出す（科目に合わせた部品は出さない）。
'use strict';
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const args = process.argv.slice(2), copy = args.includes('--copy'), dirs = args.filter(a => a !== '--copy');
if(dirs.length !== 2 || dirs.some(d => !fs.existsSync(path.join(d, 'site/app.js')))){ console.log('比べる学習アプリのフォルダを2つ指定してください'); process.exit(2); }
const read = (d, f) => { const p = path.join(d, f); return fs.existsSync(p) ? fs.readFileSync(p, 'utf8') : null; };
const keys = dirs.map(d => path.basename(path.resolve(d))), out = [], same = dirs.every(d => read(d, 'site/mk.js') != null);

// 1. 同じはずのファイル
const ALL = ['site/den.js', 'site/ans.js', 'site/ans.css', 'site/toc.js', 'site/clk.js', 'site/exam.js', 'site/pace.js', 'site/srs.js', 'site/doc.js', 'site/grade.js', 'site/sw.js', 'tools/ver.js', '.claude/skills/verify/pace.js', '.claude/skills/verify/srs.js', '.claude/skills/verify/kuten.js'], KATA = ['site/app.js', 'site/app.css', 'site/mk.js', 'tools/egov.js', 'tools/links.js', '.claude/skills/verify/check.js', '.claude/skills/verify/law.js'];
const diff = () => [...ALL, ...(same ? KATA : [])].filter(f => read(dirs[0], f) !== read(dirs[1], f));
if(!same && dirs.some(d => read(d, 'site/mk.js') != null)) console.log('片方だけに site/mk.js があるので、共通型と条文型として比べます（共通型どうしのはずなら、mk.js が消えています）');
if(copy){
  try{ execFileSync('git', ['rev-parse', '--is-inside-work-tree'], { cwd: dirs[1], stdio: 'pipe' }); }catch(e){ console.log(`${keys[1]} は git で管理されていないので、上書きしません（元に戻せないため）`); process.exit(2); }
  const l = diff(); if(l.some(f => read(dirs[0], f) == null)){ console.log(`${keys[0]} にないファイルがあります`); process.exit(2); }
  // 右のアプリに、まだコミットしていない変更があるファイルは、上書きしない
  const dirty = l.filter(f => execFileSync('git', ['status', '--porcelain', '--ignored', '--', f], { cwd: dirs[1], encoding: 'utf8' }).trim());
  if(dirty.length){ console.log(`${keys[1]} に、まだコミットしていない変更があります。先に確かめてください。\n${dirty.join('\n')}`); process.exit(2); }
  for(const f of l){ fs.mkdirSync(path.dirname(path.join(dirs[1], f)), { recursive: true }); fs.copyFileSync(path.join(dirs[0], f), path.join(dirs[1], f)); console.log(`写しました：${f}`); }
  if(l.length){ execFileSync('node', [path.join(dirs[1], 'tools/ver.js')]); console.log(`${keys[1]} の検査を通してください（node .claude/skills/verify/check.js）`); }
}
for(const f of diff()) out.push(`${f}：${dirs.some(d => read(d, f) == null) ? '片方にない' : '中身が違う'}`);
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
if(!same) for(const [k, v] of x) if(y.has(k)){ const w = y.get(k), only = (l, o) => l.filter(z => !o.includes(z) && !(z.startsWith('--') && !o.some(u => u.split(':')[0] === z.split(':')[0]))), p = only(v, w), q = only(w, v);   // 片方だけで使う色（--名前）は、違いに数えない
  if(p.length || q.length) out.push(`app.css ${k}：${keys[0]}［${p.join('; ')}］ ${keys[1]}［${q.join('; ')}］`); }

console.log(out.length ? `違い ${out.length}件\n${out.join('\n')}` : '共通の部品に、違いはありません'); process.exit(out.length ? 1 : 0);
