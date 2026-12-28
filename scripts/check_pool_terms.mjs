import assert from 'node:assert/strict'
import { createHash } from 'node:crypto'
import { readFileSync } from 'node:fs'

// Preserve published promises. Introduce a new edition for any change to them.
const editions = { v1: '887561d1e891f344c3dd1d1e974a7f7c0554de258076e95b0c97446e47004457' }
const current = 'v1'
const route = 'governance/pool-terms'
const read = path => readFileSync(path, 'utf8')
const index = read(`docs/dist/${route}/index.html`)
assert.ok(index.includes(`href="/${route}/${current}"`), 'Missing permanent link to the current pool terms')

for (const [edition, digest] of Object.entries(editions)) {
  const [terms] = read(`docs/pages/${route}/${edition}.mdx`).split('\n<details>')
  assert.equal(createHash('sha256').update(terms).digest('hex'), digest,
    `Create a new edition instead of changing pool terms ${edition}`)
  const [, version, ownership, sales] = terms.split('\n\n')
  const html = read(`docs/dist/${route}/${edition}/index.html`)
  for (const page of edition === current ? [html, index] : [html]) {
    for (const text of [version.replaceAll('**', ''), ownership, sales,
      'href="https://docs.cosmolocal.credit/governance/terms/"']) {
      assert.ok(page.includes(text), `Missing pool terms ${edition} content in built site`)
    }
    if (edition !== 'v1') continue
    const examples = page.match(/<details\b[^>]*>[\s\S]*?<\/details>/g)
      ?.find(section => section.includes('How does this work?'))
    assert.ok(examples, 'Missing pool examples')
    const rows = [...examples.matchAll(/<tr\b[^>]*>([\s\S]*?)<\/tr>/g)].slice(1)
    const values = rows.map(([, row]) => row.replace(/<[^>]*>/g, '').match(/(\d+ USD)\s*$/)?.[1])
    assert.deepEqual(values, ['100 USD', '2 USD', '1 USD', '97 USD'])
    for (const text of ['voucher worth 100 USD from the pool for 90 USD', 'returns duplicate payments',
      'completes delivery or refunds the payment', 'https://docs.cosmolocal.credit/governance/voucher-terms/v1/']) {
      assert.ok(examples.includes(text), `Missing pool example: ${text}`)
    }
    assert.ok(page.includes('Pool operator checklist'))
  }
}
console.log('Verified the pool terms index and permanent editions.')
