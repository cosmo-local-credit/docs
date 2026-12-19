import copy from '../i18n/production-notices.json'
import revisions from '../i18n/production-locales.json'

export function ProductionUpdateNotice({ locale, sourcePath }: { locale: string; sourcePath: string }) {
  const publication = sourcePath === '/white-paper' || (
    sourcePath.startsWith('/white-paper/') && sourcePath !== '/white-paper/archive'
  )
  const pending = locale !== 'en' && !(revisions.current as readonly string[]).includes(locale) && copy.routes.includes(sourcePath)
  if (!publication && !pending) return null
  const fullPublication = publication && locale === 'en'
  return (
    <aside
      className="production-update-note"
      data-production-update={publication ? 'publication' : 'pending'}
      lang="en"
      dir="ltr"
      aria-label={fullPublication ? copy.publication.label : copy.pending.label}
    >
      <p><strong>{fullPublication ? copy.publication.label : copy.pending.label} — {copy.date}</strong></p>
      <p>{fullPublication ? copy.publication.body : copy.pending.body}</p>
      <p>
        <a
          href={publication ? '/introduction/concepts#values-credit-limits-and-fees' : sourcePath}
          hrefLang="en"
          data-english-source="true"
        >
          {fullPublication ? copy.publication.conceptsLink : copy.pending.link}
        </a>
        {publication && <>{' · '}<a href="https://software.cosmolocal.credit/contracts/pools#credit-limits-and-direct-contributions" hrefLang="en">{copy.publication.softwareLink}</a></>}
      </p>
    </aside>
  )
}
