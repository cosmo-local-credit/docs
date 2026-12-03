import type { ReactNode } from 'react'
import { WhitePaperServiceContext } from './CLCServiceContext'
import type { LiveServiceMessages } from '../i18n/live-service'

export type SoftwareReadingNote = {
  label: string
  body: string
  link: string
}

export function WhitePaperReadingContext({
  children,
  note,
  liveService,
}: {
  children: ReactNode
  note: SoftwareReadingNote
  liveService?: LiveServiceMessages
}) {
  return (
    <>
      <aside
        className="software-reference-note"
        aria-label={liveService ? liveService.whitePaper.label : note.label}
        data-live-service-context={liveService ? 'true' : undefined}
      >
        {liveService && <WhitePaperServiceContext messages={liveService} />}
        {!liveService && <p>{note.body}</p>}
        <a href="https://software.cosmolocal.credit/" hrefLang="en">{note.link}</a>
      </aside>
      {children}
    </>
  )
}
