const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const html = fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const script = html.split('<script>')[1].split('</script>')[0];
new vm.Script(script);
const start=script.indexOf('const QR = (() => {');
const end=script.indexOf('})();',script.indexOf('return { encode };',start))+5;
const qr=vm.runInNewContext(script.slice(start,end)+'\nQR',{TextEncoder});
for(const payload of ['https://example.com','hello world','WIFI:T:WPA;S:Test;P:demo;;','https://wa.me/15550123456']) for(const ecc of ['L','M','Q','H']) test(payload+' '+ecc,()=>{const q=qr.encode(payload,ecc,1,'auto');assert.equal(q.ecl,ecc);assert.equal(q.size,17+4*q.version);assert.equal(q.modules.length,q.size);for(const row of q.modules) assert.equal(row.length,q.size);});


// Guard the repository's navigation and screenshot paths without adding dependencies.
test('documentation links and local images resolve', () => {
    const root = path.resolve(__dirname, '..');
    const docs = [];
    const walk = dir => {
        for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
            const full = path.join(dir, entry.name);
            if (entry.isDirectory()) walk(full);
            else if (entry.name.endsWith('.md')) docs.push(full);
        }
    };
    for (const entry of fs.readdirSync(root, { withFileTypes: true })) {
        if (entry.isFile() && entry.name.endsWith('.md')) docs.push(path.join(root, entry.name));
    }
    walk(path.join(root, 'docs'));
    const missing = [];
    for (const file of docs) {
        const source = fs.readFileSync(file, 'utf8');
        const matches = [
            ...source.matchAll(/\]\(([^)\s]+)\)/g),
            ...source.matchAll(/<(?:img|a)\b[^>]*\b(?:src|href)="([^"]+)"/gi),
        ];
        for (const [, target] of matches) {
            if (/^(?:[a-z][a-z0-9+.-]*:|\/\/|#)/i.test(target)) continue;
            const local = decodeURIComponent(target.split('#')[0]);
            if (!local) continue;
            const resolved = path.resolve(path.dirname(file), local);
            if (!fs.existsSync(resolved)) missing.push(path.relative(root, file) + ' -> ' + target);
        }
    }
    assert.deepEqual(missing, []);
});
