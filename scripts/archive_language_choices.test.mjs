import assert from 'node:assert/strict'
import test from 'node:test'
import { withoutArchiveLanguageChoices } from './archive_language_choices.mjs'

test('only the exact canonical native-name chooser is excluded from prose diagnostics', () => {
  const chooser = '[English](https://example.test/en.pdf) · [العربية](https://example.test/ar.pdf) · [中文](https://example.test/zh.pdf)'
  assert.equal(withoutArchiveLanguageChoices(`རྫོང་ཁ\n${chooser}\nམཇུག`, chooser), 'རྫོང་ཁ\nམཇུག')
  assert.ok(withoutArchiveLanguageChoices(`錯誤\n${chooser}`, chooser).includes('錯誤'))
  assert.ok(withoutArchiveLanguageChoices(`${chooser} 錯誤`, chooser).includes('錯誤'))
  assert.equal(withoutArchiveLanguageChoices(chooser, undefined), chooser)
})
