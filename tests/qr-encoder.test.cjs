const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const html = fs.readFileSync(path.join(__dirname, '../index.html'), 'utf8');
const script = html.split('<script>')[1].split('</script>')[0];
new vm.Script(script);

const start = script.indexOf('const QR = (() => {');
const end = script.indexOf('})();', script.indexOf('return { encode };', start)) + 5;
const qr = vm.runInNewContext(script.slice(start, end) + '\nQR', { TextEncoder });
const payloads = ['https://example.com', 'hello world', 'WIFI:T:WPA;S:Test;P:demo;;', 'https://wa.me/15550123456'];

for (const payload of payloads) {
    for (const level of ['L', 'M', 'Q', 'H']) {
        test(`${payload} ${level}`, () => {
            const result = qr.encode(payload, level, 1, 'auto');
            assert.equal(result.ecl, level);
            assert.equal(result.size, 17 + 4 * result.version);
            assert.equal(result.modules.length, result.size);
            for (const row of result.modules) assert.equal(row.length, result.size);
        });
    }
}
