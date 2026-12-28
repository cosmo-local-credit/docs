import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'

// Existing vouchers point at an edition, not at the index. Keep each edition
// online unchanged and add a new entry when adopting revised terms.
const editions = {
  v1: 'ef76c985a730097bcc3456f4669807c29843f894d94efff0943ce7486a7211a1',
}
const current = 'v1'
const route = 'governance/voucher-terms'
const read = path => readFileSync(path, 'utf8')
const index = read(`docs/dist/${route}/index.html`)
assert.ok(index.includes(`href="/${route}/${current}"`), 'Missing permanent link to current voucher terms')

for (const [edition, digest] of Object.entries(editions)) {
  const source = read(`docs/pages/${route}/${edition}.mdx`)
  const [terms] = source.split('\n<details>')
  assert.equal(createHash('sha256').update(terms).digest('hex'), digest,
    `Create a new edition instead of changing voucher terms ${edition}`)
  const [, version, promise, redemption] = terms.split('\n\n')
  const html = read(`docs/dist/${route}/${edition}/index.html`)
  for (const page of edition === current ? [html, index] : [html]) {
    for (const text of [version.replaceAll('**', ''), promise, redemption,
      'href="https://docs.cosmolocal.credit/governance/terms/"']) {
      assert.ok(page.includes(text), `Missing voucher terms ${edition} content in built site`)
    }
    if (edition === 'v1') {
      const examples = page.match(/<details\b[^>]*>[\s\S]*?<\/details>/g)
        ?.find(section => section.includes('How does this work?'))
      assert.ok(examples, 'Missing voucher examples')
      const cells = [...examples.matchAll(/<td\b[^>]*>([\s\S]*?)<\/td>/g)]
        .map(([, cell]) => cell.replace(/<[^>]*>/g, '').trim())
      const expected = [500, 100, 400, 0, 100, 100, 0, 0, 60, 60, 0, 40]
      assert.deepEqual(cells, expected.map(amount => `${amount} USD`), 'Incorrect voucher examples or units')
      assert.ok(examples.includes('exchanged for 80 USD, the issuer still accepts it for 100 USD'))
      assert.ok(page.includes('Issuer checklist'), 'Missing issuer checklist')
    }
  }
}
console.log('Verified the voucher terms index and permanent editions.')
