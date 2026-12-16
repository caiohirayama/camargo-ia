const test = require('node:test');
const assert = require('node:assert/strict');
const { normalizeProduto } = require('../src/services/productService');

test('unidades por caixa vem do de-para pelo código interno', () => {
  assert.equal(normalizeProduto({ codigo_interno: '2011980128309' }).unidades_por_caixa, 6); // Tanqueray Bossa Nova
  assert.equal(normalizeProduto({ codigo_interno: '87196' }).unidades_por_caixa, 1); // Amstel 269ml FD/12
  assert.equal(normalizeProduto({ codigo_interno: 'nao-existe' }).unidades_por_caixa, null);
});
