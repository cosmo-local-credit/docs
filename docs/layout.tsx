import type { ReactNode } from 'react'
import { MDXProvider } from 'vocs/mdx-react'

import { SiteControls } from './components/SiteControls'
import { MinimumTermsSupplement } from './components/MinimumTermsSupplement'
import { HeadingAliases } from './components/HeadingAliases'
import { EnglishSourceLinks } from './components/EnglishSourceLinks'
import { WhitePaperReadingContext, type SoftwareReadingNote } from './components/WhitePaperReadingContext'
import { englishPath, routeLocale } from './i18n/routes'
import softwareDocsRollout from './i18n/software-docs-rollout.json'
import { liveServiceMessages } from './i18n/live-service'
import { ProductionUpdateNotice } from './components/ProductionUpdateNotice'
import productionNotices from './i18n/production-notices.json'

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
  const needsUpdateNotice = (sourcePath === '/white-paper' || (
    sourcePath.startsWith('/white-paper/') && sourcePath !== '/white-paper/archive'
  )) || (locale !== 'en' && productionNotices.routes.includes(sourcePath))
  const ContextWrapper = (components as Partial<typeof englishComponents>).wrapper
  const withUpdates = needsUpdateNotice ? {
    wrapper: ({ children }: { children: ReactNode }) => (
      <>
        <ProductionUpdateNotice locale={locale} sourcePath={sourcePath} />
        {ContextWrapper ? <ContextWrapper>{children}</ContextWrapper> : children}
      </>
    ),
  } : components
  return (
    <>
      <SiteControls initialPath={path} />
      <MDXProvider components={withUpdates}>
        <EnglishSourceLinks path={path}>
          <HeadingAliases path={path}>
            {sourcePath === '/governance/terms'
              ? <MinimumTermsSupplement>{children}</MinimumTermsSupplement>
              : children}
          </HeadingAliases>
        </EnglishSourceLinks>
      </MDXProvider>
    </>
  )
}
