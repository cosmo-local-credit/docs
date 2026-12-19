import copy from '../i18n/production-notices.json'
import revisions from '../i18n/production-locales.json'
import publicationNotices from '../i18n/production-publication-notices.json'
import publicationLinks from '../i18n/production-publication-links.json'

export function ProductionUpdateNotice({ locale, sourcePath }: { locale: string; sourcePath: string }) {
  const publication = sourcePath === '/white-paper' || (
    sourcePath.startsWith('/white-paper/') && sourcePath !== '/white-paper/archive'
  )
  const pending = locale !== 'en' && !(revisions.current as readonly string[]).includes(locale) && copy.routes.includes(sourcePath)
  if (!publication && !pending) return null
  // A preserved publication needs the dated implementation clarification,
  // regardless of language. It is not a pending translation of a guide.
  const translatedLocale = Object.prototype.hasOwnProperty.call(publicationNotices.locales, locale)
    ? locale as keyof typeof publicationNotices.locales : 'en'
  const notice = publicationNotices.locales[translatedLocale]
  const language = publication ? translatedLocale : 'en'
  return (
    <aside
      className="production-update-note"
      data-production-update={publication ? 'publication' : 'pending'}
      lang={language}
      dir={language === 'ar' ? 'rtl' : 'ltr'}
      aria-label={publication ? notice.label : copy.pending.label}
    >
      <p><strong>{publication ? notice.label : copy.pending.label} — {publication ? notice.date : copy.date}</strong></p>
      <p>{publication ? notice.body : copy.pending.body}</p>
      <p>
        <a
          href={publication ? publicationLinks[translatedLocale] : sourcePath}
          hrefLang={language}
          data-english-source={language === 'en' ? 'true' : undefined}
        >
          {publication ? notice.conceptsLink : copy.pending.link}
        </a>
        {publication && <>{' · '}<a href="https://software.cosmolocal.credit/contracts/pools#credit-limits-and-direct-contributions" hrefLang="en">{notice.softwareLink}</a></>}
      </p>
    </aside>
  )
}
