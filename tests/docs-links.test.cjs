const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

test('documentation links, image paths, and section anchors resolve', () => {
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
    walk(path.join(root, '.github'));

    const headingIds = source => new Set(
        Array.from(source.matchAll(/^#{1,6}[ \t]+(.+)$/gm), ([, heading]) =>
            heading.trim().toLowerCase().replace(/[^\p{L}\p{M}\p{N}_ -]/gu, '').replaceAll(' ', '-'))
    );
    const missing = [];
    for (const file of docs) {
        const source = fs.readFileSync(file, 'utf8');
        const matches = [
            ...Array.from(source.matchAll(/\]\((?:<([^>]+)>|([^)\s]+))(?:[ \t]+[^)]*)?\)/g),
                ([, enclosed, bare]) => enclosed ?? bare),
            ...Array.from(source.matchAll(/<(?:img|a)\b[^>]*\b(?:src|href)="([^"]+)"/gi), ([, target]) => target),
        ];
        for (const target of matches) {
            if (/^(?:[a-z][a-z0-9+.-]*:|\/\/)/i.test(target)) continue;
            const [local, fragment] = target.split('#', 2).map(decodeURIComponent);
            const resolved = local ? path.resolve(path.dirname(file), local) : file;
            const description = path.relative(root, file) + ' -> ' + target;
            if (!fs.existsSync(resolved)) {
                missing.push(description);
            } else if (fragment && path.extname(resolved) === '.md') {
                const targetSource = resolved === file ? source : fs.readFileSync(resolved, 'utf8');
                if (!headingIds(targetSource).has(fragment)) missing.push(description);
            }
        }
    }
    assert.deepEqual(missing, []);
});
