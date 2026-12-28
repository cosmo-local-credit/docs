import type { ElementType, HTMLAttributes, ReactNode } from 'react'
import { MDXProvider } from 'vocs/mdx-react'

type HeadingProps = HTMLAttributes<HTMLHeadingElement>

// Keep the dated English supplement distinct from the approved v1.1 body
// and translations. Every edition numbers Eligibility and authority as §3.
export function MinimumTermsSupplement({ children }: { children: ReactNode }) {
  return (
    <MDXProvider components={(inherited) => {
      const Heading = (inherited.h2 ?? 'h2') as ElementType<HeadingProps>
      return {
        ...inherited,
        h2: (props: HeadingProps) => (
          <>
            {props.id?.startsWith('3-') && <MinimumTerms />}
            <Heading {...props} />
          </>
        ),
      }
    }}>
      {children}
    </MDXProvider>
  )
}

function MinimumTerms() {
  return (
    <section className="production-update-note" id="minimum-voucher-and-pool-terms"
      aria-labelledby="minimum-terms-title" lang="en" dir="ltr">
      <p><strong id="minimum-terms-title">Minimum Voucher and Pool Terms</strong></p>
      <p>Supplement to Section 2 · Effective <time dateTime="2026-12-28">28 December 2026</time></p>
      <p>
        All Vouchers and Pools created or operated through Cosmo-Local Credit are subject to the applicable{' '}
        <a href="/governance/voucher-terms/v1/" hrefLang="en" data-english-source="true">Minimum Voucher Terms and Conditions</a> and{' '}
        <a href="/governance/pool-terms/v1/" hrefLang="en" data-english-source="true">Minimum Pool Terms and Conditions</a>.
      </p>
      <p>
        Issuers and Pool operators may specify additional terms and conditions. These must be consistent with the
        applicable minimum terms and applicable law. Where additional terms conflict with the minimum terms, the
        minimum terms prevail.
      </p>
      <p>
        Existing listings are covered under the separate collective approval reported by Grassroots Economics
        Foundation. Previously acquired rights and agreed transaction terms remain in force. Section 24 continues
        to govern changes to the Terms of Service.
      </p>
    </section>
  )
}
