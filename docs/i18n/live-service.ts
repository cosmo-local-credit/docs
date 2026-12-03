import type { SupportedLocale } from './locales'
import messages0 from './live-service.en.json'
import messages1 from './live-service.fr.json'
import messages2 from './live-service.es.json'
import messages3 from './live-service.pt.json'
import messages4 from './live-service.it.json'
import messages5 from './live-service.sw.json'
import messages6 from './live-service.de.json'
import messages7 from './live-service.uk.json'
import messages8 from './live-service.sr.json'
import messages9 from './live-service.ar.json'

export type LiveServiceMessages = typeof messages0

export const liveServiceMessages: Partial<Record<SupportedLocale, LiveServiceMessages>> = {
  'en': messages0,
  'fr': messages1,
  'es': messages2,
  'pt': messages3,
  'it': messages4,
  'sw': messages5,
  'de': messages6,
  'uk': messages7,
  'sr': messages8,
  'ar': messages9,
}
