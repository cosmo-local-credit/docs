// Native language names are identifiers, not accidental foreign prose. Only
// the exact English-source archive chooser is exempt from script diagnostics.
export function withoutArchiveLanguageChoices(text, canonicalLine) {
  if (!canonicalLine?.startsWith('[English](')) return text
  return text.split('\n').filter(line => line !== canonicalLine).join('\n')
}
