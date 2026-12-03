import type { ReactNode } from 'react'
import { MDXProvider } from 'vocs/mdx-react'

import { SiteControls } from './components/SiteControls'
import { HeadingAliases } from './components/HeadingAliases'
import { EnglishSourceLinks } from './components/EnglishSourceLinks'
import { WhitePaperReadingContext, type SoftwareReadingNote } from './components/WhitePaperReadingContext'
import { englishPath, routeLocale } from './i18n/routes'
import softwareDocsRollout from './i18n/software-docs-rollout.json'
import { liveServiceMessages } from './i18n/live-service'

// MDX's wrapper adds web context inside the article without changing the paper
// source used for publication, search/LLM text, or PDF generation.
function WhitePaperWrapper({ children }: { children: ReactNode }) {
  return <WhitePaperReadingContext liveService={liveServiceMessages.en} note={softwareDocsRollout.locales.en.readingNote}>{children}</WhitePaperReadingContext>
}

const englishComponents = { wrapper: WhitePaperWrapper }

export default function Layout({ children, path }: { children: ReactNode; path: string }) {
  const locale = routeLocale(path)
  const state = softwareDocsRollout.locales[locale]
  const note: SoftwareReadingNote | null = state.readingNoteStatus === 'current' ? state.readingNote : null
  const sourcePath = englishPath(path)
  const liveService = liveServiceMessages[locale]
  const currentLocalizedPaper = liveService && (
    sourcePath === '/white-paper' || (sourcePath.startsWith('/white-paper/') && sourcePath !== '/white-paper/archive')
  )
  const components = (sourcePath === '/white-paper' || currentLocalizedPaper) && note
    ? locale === 'en' ? englishComponents : {
      wrapper: ({ children }: { children: ReactNode }) =>
        <WhitePaperReadingContext liveService={liveService} note={note}>{children}</WhitePaperReadingContext>,
    }
    : {}
  return (
    <>
      <SiteControls initialPath={path} />
      <MDXProvider components={components}>
        <EnglishSourceLinks path={path}>
          <HeadingAliases path={path}>{children}</HeadingAliases>
        </EnglishSourceLinks>
      </MDXProvider>
    </>
  )
}
