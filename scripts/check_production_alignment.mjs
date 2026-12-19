import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { resolve } from 'node:path'
import { productionAlignment, validateProductionAlignment } from './production_alignment.mjs'

const errors = validateProductionAlignment()
if (errors.length) {
  console.error(errors.join('\n'))
  process.exit(1)
}
if (process.argv.includes('--built')) {
  const read = (path) => readFileSync(resolve('docs/dist', path, 'index.html'), 'utf8')
  for (const [route] of Object.entries(productionAlignment.source.routes)) {
    assert.ok(read(route.slice(1)).includes('Cosmo-Local Credit'), `${route}: current English page missing`)
    for (const locale of Object.keys(productionAlignment.locales).filter((item) => item !== 'en')) {
      const html = read(`${locale}${route}`)
      assert.ok(html.includes('data-production-update="pending"'), `${locale}${route}: pending revision notice missing`)
      assert.ok(html.includes(`href="${route}"`) && html.includes('data-english-source="true"'), `${locale}${route}: English revision link missing`)
    }
  }
  for (const name of ['white-paper', 'white-paper/chapter-13-jargon-plain-language-glossary']) {
    assert.ok(read(name).includes('data-production-update="publication"'), `${name}: dated publication clarification missing`)
  }
  for (const filename of ['llms.txt', 'llms-full.txt']) {
    const text = readFileSync(resolve('docs/dist', filename), 'utf8')
    assert.ok(text.includes('Current implementation clarification'), `${filename}: current implementation guidance missing`)
  }
}
console.log(`Verified production alignment: ${Object.keys(productionAlignment.source.routes).length} English revisions; 16 translations explicitly pending; ${Object.keys(productionAlignment.frozenFiles).length} frozen artifacts preserved.`)
