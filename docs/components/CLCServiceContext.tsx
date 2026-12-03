import { Fragment } from 'react'

import copy from '../i18n/live-service.en.json'
import type { LiveServiceMessages } from '../i18n/live-service'

export function FoundationLink() {
  return <a href="https://grassecon.org">{copy.organization}</a>
}

function LinkedMessage({ text }: { text: string }) {
  return text.split(/(\{organization\}|\{app\})/).map((part, index) => (
    <Fragment key={index}>
      {part === '{organization}' ? <FoundationLink /> : part === '{app}'
        ? <a href="https://cosmolocal.credit">cosmolocal.credit</a>
        : part}
    </Fragment>
  ))
}

export function CLCServiceByline({ messages = copy }: { messages?: LiveServiceMessages }) {
  return <p className="about-overview__attribution"><LinkedMessage text={messages.byline} /></p>
}

export function FoundationAttribution({ text }: { text: string }) {
  return <LinkedMessage text={text.replace(copy.organization, '{organization}')} />
}

// Reader context is separate from the versioned White Paper source and PDF.
// Only English uses this catalog until each translation receives review.
export function WhitePaperServiceContext({ messages = copy }: { messages?: LiveServiceMessages }) {
  return (
    <>
      <p>
        <strong><LinkedMessage text={messages.whitePaper.live} /></strong>{' '}
        <LinkedMessage text={messages.whitePaper.operator} />
      </p>
      <p>{messages.whitePaper.scope}</p>
      <p>{messages.whitePaper.copyright}</p>
    </>
  )
}
