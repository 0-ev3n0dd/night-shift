import { readFileSync, writeFileSync, existsSync, renameSync } from 'node:fs';
import { createServer } from 'node:http';
import { createHash } from 'node:crypto';
import { Script } from 'node:vm';
import { fileURLToPath } from 'node:url';

process.chdir(fileURLToPath(new URL('.', import.meta.url)));
const read = path => readFileSync(path, 'utf8');
const cmd = process.argv[2];
const draft = 'night-shift.draft.html';
const digest = s => createHash('sha256').update(s).digest('hex');
const live = read('index.html');
const assets = live.split('\n').filter(line =>
  line.startsWith("const poolAtlas='data:image/png;base64,") ||
  line.startsWith("if(hero)hero.src='data:image/png;base64,") || line.startsWith('const audioBank='));
if (assets.length !== 3) throw Error('Expected the title image, water atlas and audio bank in index.html.');
const tag = i => '// embedded-asset-' + i + '-' + digest(live);
function build() {
  let source = live;
  if (existsSync(draft)) {
    source = read(draft);
    assets.forEach((line, i) => {
      const parts = source.split(tag(i));
      if (parts.length !== 2) throw Error('Draft has stale or missing asset markers. Back it up and start a fresh draft.');
      source = parts.join(line);
    });
  }
  const scripts = [...source.matchAll(/<script>([\s\S]*?)<\/script>/gi)];
  if (scripts.length !== 1 || !source.includes('id="view"')) throw Error('Check the game canvas and inline script.');
  new Script(scripts[0][1], {filename:'game.js', displayErrors:false});
  return source;
}
if (cmd === 'edit') {
  if (!existsSync(draft)) {
    const small = assets.reduce((html,line,i) => html.replace(line,tag(i)),live);
    writeFileSync(draft,small,{flag:'wx'});
  }
  build();
  console.log('Edit ' + draft + '. Run node dev.mjs pack before committing.');
} else if (cmd === 'check') {
  const source = build();
  if (process.argv.includes('--packed') && source !== live)
    throw Error('The draft differs from index.html. Pack before building desktop archives.');
  console.log('Canvas, asset markers and JavaScript syntax OK.');
} else if (cmd === 'pack') {
  if (!existsSync(draft)) throw Error('Run node dev.mjs edit first.');
  let next = build();
  if (process.argv[3] === '--pool-art') {
    const png = readFileSync(process.argv[4]);
    if (png.length < 33 || png.toString('hex',0,8) !== '89504e470d0a1a0a' ||
        png.readUInt32BE(16) !== 1024 || !png.readUInt32BE(20) || png.readUInt32BE(20) % 256 !== 0)
      throw Error('Expected a water atlas from tests/pool_atlas.py');
    const old = assets.find(line => line.startsWith("const poolAtlas="));
    next = next.replace(old, "const poolAtlas='data:image/png;base64," + png.toString('base64') + "';");
  }
  const tmp = 'night-shift.tmp.html';
  writeFileSync(tmp,next,{flag:'wx'});
  renameSync(tmp,'index.html');
  // Keep the draft usable for further edits after saving.
  let saved = read(draft);
  for (let i=0;i<assets.length;i++) saved=saved.replace(tag(i),tag(i).replace(digest(live),digest(next)));
  writeFileSync(draft,saved);
  console.log('Saved index.html. Review git status before committing.');
} else if (cmd === 'preview') {
  const port = Number(process.env.PORT || 8000);
  createServer((req,res) => {
    if (!['/','/index.html'].includes(req.url.split('?')[0])) return res.writeHead(404).end();
    try {
      const html = build();
      res.writeHead(200,{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store'}).end(html);
    } catch (err) {
      res.writeHead(500,{'Content-Type':'text/plain'}).end(err.message);
    }
  }).listen(port,'127.0.0.1',()=>console.log('Preview http://127.0.0.1:'+port));
} else {
  console.log('Usage: node dev.mjs edit | preview | check | pack [--pool-art PATH]');
}

