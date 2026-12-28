import en from './navigation/en.json'
import ar from './navigation/ar.json'
import de from './navigation/de.json'
import dz from './navigation/dz.json'
import es from './navigation/es.json'
import fil from './navigation/fil.json'
import fr from './navigation/fr.json'
import hi from './navigation/hi.json'
import it from './navigation/it.json'
import nl from './navigation/nl.json'
import nlBE from './navigation/nl-BE.json'
import pt from './navigation/pt.json'
import sr from './navigation/sr.json'
import sw from './navigation/sw.json'
import uk from './navigation/uk.json'
import zh from './navigation/zh.json'
import zhHant from './navigation/zh-Hant.json'
import {
  DOCUMENTATION_LOCALES,
  hasLocalizedDocumentation,
  type SupportedLocale,
} from './locales'
import { localizedPath, policyNavigationForLocale } from './routes'

type NavigationMessages = {
  groups: Record<keyof typeof en.groups, string>
  items: Record<string, string>
}

export const navigationMessages: Record<SupportedLocale, NavigationMessages> = {
  ar,
  de,
  dz,
  en,
  es,
  fil,
  fr,
  hi,
  it,
  nl,
  'nl-BE': nlBE,
  pt,
  sr,
  sw,
  uk,
  zh,
  'zh-Hant': zhHant,
}

const whitePaperChapterItems = [
  ['chapter01', '/white-paper/chapter-01-commitment-pooling-protocol-cpp-the-core-primitive'],
  ['chapter02', '/white-paper/chapter-02-the-accounting-shift-from-assets-to-trust'],
  ['chapter03', '/white-paper/chapter-03-velocity-of-settlement-why-liquidity-providers-should-care'],
  ['chapter04', '/white-paper/chapter-04-reusable-forward-style-collateral'],
  ['chapter05', '/white-paper/chapter-05-from-isolated-pools-to-a-federated-network'],
  ['chapter06', '/white-paper/chapter-06-the-missing-piece-network-level-liquidity-governance'],
  ['chapter07', '/white-paper/chapter-07-clc-stewardship-and-the-clc-token'],
  ['chapter08', '/white-paper/chapter-08-technical-scope-growth'],
  ['chapter09', '/white-paper/chapter-09-economics-for-lps'],
  ['chapter10', '/white-paper/chapter-10-comprehensive-risk-framework'],
  ['chapter11', '/white-paper/chapter-11-governance-mechanics'],
  ['chapter12', '/white-paper/chapter-12-lp-term-sheet-non-binding-outline'],
  ['chapter13', '/white-paper/chapter-13-jargon-plain-language-glossary'],
  ['chapter14', '/white-paper/chapter-14-kpis-health-indicators'],
  ['chapter15', '/white-paper/chapter-15-roadmap-indicative'],
  ['chapter16', '/white-paper/chapter-16-values-evaluation-template-for-listings-liquidity-mandates'],
  ['chapter17', '/white-paper/chapter-17-legal-compliance-note'],
  ['chapter18', '/white-paper/chapter-18-conclusion'],
] as const

const whitePaperAppendixItems = [
  ['appendixA', '/white-paper/appendix-a-math-box'],
  ['appendixB', '/white-paper/appendix-b-fee-waterfall'],
  ['appendixC', '/white-paper/appendix-c-kpi-definitions'],
  ['appendixD', '/white-paper/appendix-d-launch-parameters'],
  ['appendixE', '/white-paper/appendix-e-worked-example'],
  ['appendixF', '/white-paper/appendix-f-dataroom-checklist'],
] as const

export type SidebarItem = {
  text: string
  link?: string
  items?: SidebarItem[]
}

export function sidebarForLocale(locale: SupportedLocale): SidebarItem[] {
  const documentationLocale = hasLocalizedDocumentation(locale) ? locale : 'en'
  const messages = navigationMessages[documentationLocale]
  const policyMessages = policyNavigationForLocale(documentationLocale)
  const link = (path: string) => localizedPath(path, documentationLocale)
  return [
    {
      text: messages.groups.introduction,
      items: [
        { text: messages.items.gettingStarted, link: link('/introduction/getting-started') },
        { text: messages.items.concepts, link: link('/introduction/concepts') },
        { text: messages.items.example, link: link('/introduction/example') },
        { text: messages.items.history, link: link('/introduction/history') },
      ],
    },
    {
      text: messages.groups.protocol,
      items: [
        { text: messages.items.overview, link: link('/protocol/overview') },
        { text: messages.items.smartContracts, link: link('/protocol/smart-contracts') },
        { text: messages.items.networkArchitecture, link: link('/protocol/network') },
      ],
    },
    {
      text: messages.groups.governance,
      items: [
        { text: messages.items.governanceMechanics, link: link('/governance/mechanics') },
      ],
    },
    ...(policyMessages
      ? [{
        text: policyMessages.policies,
        link: link('/governance/policies'),
        items: [
          { text: policyMessages.privacy, link: link('/governance/privacy') },
          { text: policyMessages.dataProtection, link: link('/governance/data-protection') },
          { text: policyMessages.childSafeguarding, link: link('/governance/child-safeguarding') },
          { text: messages.items.terms, link: link('/governance/terms') },
          ...(documentationLocale === 'en' ? [
            { text: 'Voucher Terms and Conditions', link: '/governance/voucher-terms' },
            { text: 'Pool Terms and Conditions', link: '/governance/pool-terms' },
          ] : []),
        ],
      }]
      : []),
    {
      text: messages.groups.whitePaper,
      link: link('/white-paper'),
      items: [
        {
          text: messages.items.executiveSummary,
          link: link('/white-paper/executive-summary'),
        },
        {
          text: messages.groups.chapters,
          items: whitePaperChapterItems.map(([key, path]) => ({
            text: messages.items[key],
            link: link(path),
          })),
        },
        {
          text: messages.groups.appendices,
          items: whitePaperAppendixItems.map(([key, path]) => ({
            text: messages.items[key],
            link: link(path),
          })),
        },
      ],
    },
  ]
}

export const localizedSidebars = Object.fromEntries(
  DOCUMENTATION_LOCALES.map((code) => [
    code === 'en' ? '/' : `/${code}/`,
    sidebarForLocale(code),
  ]),
) as Record<string, SidebarItem[]>
