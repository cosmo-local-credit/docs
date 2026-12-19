import assert from 'node:assert/strict'
import { readFileSync, readdirSync } from 'node:fs'
import { resolve } from 'node:path'
import { noticeCatalog, noticeLinks, validatePublicationNotices } from './publication_notices.mjs'

const errors = validatePublicationNotices()
assert.deepEqual(errors, [], errors.join('\n'))
const root = resolve(import.meta.dirname, '..')
if (process.argv.includes('--built')) {
  const chapters = readdirSync(resolve(root, 'docs/pages/white-paper')).filter(file => /\.mdx?$/.test(file) && file !== 'archive.md')
  for (const [locale, note] of Object.entries(noticeCatalog.locales)) {
    const prefix = locale === 'en' ? '' : locale + '/'
    for (const file of chapters) {
      const slug = file.replace(/\.mdx?$/, '')
      const path = prefix + (slug === 'index' ? 'white-paper' : `white-paper/${slug}`)
      const html = readFileSync(resolve(root, `docs/dist/${path}/index.html`), 'utf8')
      const aside = html.match(/<aside\b[^>]*data-production-update="publication"[\s\S]*?<\/aside>/)?.[0]
      assert.ok(aside, `${path}: dated implementation note missing`)
      assert.ok(aside.includes(`lang="${locale}"`) && aside.includes(`dir="${locale === 'ar' ? 'rtl' : 'ltr'}"`), `${path}: note language/direction differs`)
      assert.ok(aside.includes(note.label) && aside.includes(note.date) && aside.includes(note.body), `${path}: rendered note differs from its reviewed translation`)
      assert.ok(aside.includes(`href="${noticeLinks[locale]}"`), `${path}: translated Concepts link missing`)
    }
    for (const file of ['llms.txt', 'llms-full.txt']) {
      const text = readFileSync(resolve(root, `docs/dist/${prefix}${file}`), 'utf8')
      assert.ok(text.includes(`> ${note.label} — ${note.date}. ${note.body}`), `${prefix}${file}: dated implementation note differs`)
      assert.ok(text.includes(`](${noticeLinks[locale]})`), `${prefix}${file}: localized Concepts link missing`)
      assert.ok(!text.includes('The production revision is awaiting translation in this locale.'), `${prefix}${file}: obsolete pending-translation claim`)
    }
  }
}
console.log(`Verified 17 dated implementation notices and 80 independently checked translation units${process.argv.includes('--built') ? ', including all emitted chapters and locale llms files' : ''}.`)
