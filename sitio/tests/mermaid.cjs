const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const file = require('node:path').join(__dirname, '../app.js');
(async () => {
  const diagrams = ['valid', 'invalid', 'also valid'].map(text => ({textContent: text, innerHTML: text}));
  let rendering = false;
  let overlapping = false;
  const codeBlock = {buttons: [], appendChild(button) { this.buttons.push(button); }};
  for (const diagram of diagrams) diagram.appendChild = button => { diagram.textContent += button.textContent; };
  const noElements = () => [];
  const window = {addEventListener() {}};
  const store = {getItem() { return null; }, setItem() {}};
  vm.runInNewContext(fs.readFileSync(file, 'utf8'), {
    window, localStorage: store,
    document: {body: {getAttribute: () => null}, readyState: 'complete', getElementById: () => null, querySelector: () => null,
      createElement: () => ({addEventListener() {}}),
      querySelectorAll(selector) {
        if (selector === 'pre.mermaid') return diagrams;
        if (selector === '.cuerpo pre') return [codeBlock, ...diagrams];
        if (selector === '.cuerpo pre:not(.mermaid)') return [codeBlock];
        return noElements();
      }, addEventListener() {}},
    mermaid: {initialize() {}, async render(id, text) {
      if (rendering) overlapping = true;
      rendering = true;
      await new Promise(resolve => setImmediate(resolve));
      rendering = false;
      if (text === 'invalid' || text.includes('Copiar')) throw Error('invalid diagram');
      return {svg: `<svg id="${id}"></svg>`};
    }}
  });
  for (let i = 0; i < diagrams.length + 1; i++) await new Promise(resolve => setImmediate(resolve));
  assert.equal(overlapping, false, 'Render diagrams sequentially in the shared document');
  assert.deepEqual(codeBlock.buttons.map(b => b.textContent), ['Copiar']);
  assert.equal(diagrams[2].innerHTML, '<svg id="mmdg-2"></svg>');
  assert.equal(diagrams[0].innerHTML, '<svg id="mmdg-0"></svg>');
  assert.equal(diagrams[1].innerHTML, 'invalid');
})().catch(error => { console.error(error); process.exitCode = 1; });
