// Site shell, from the Astryx `shell-top-nav` template: AppShell + TopNav with a Products mega menu,
// then a footer built from Layout primitives. Theme: CAS (navy #012550, Archivo + Inter).
import type {ReactNode} from 'react';
import * as stylex from '@stylexjs/stylex';
import {Theme, MediaTheme} from '@astryxdesign/core/theme';
import {AppShell} from '@astryxdesign/core/AppShell';
import {TopNav, TopNavHeading, TopNavItem, TopNavMegaMenu, TopNavMegaMenuItem, TopNavMegaMenuFeaturedCard} from '@astryxdesign/core/TopNav';
import {Button} from '@astryxdesign/core/Button';
import {Grid} from '@astryxdesign/core/Grid';
import {Stack, VStack, HStack} from '@astryxdesign/core/Layout';
import {Section} from '@astryxdesign/core/Section';
import {Text, Heading} from '@astryxdesign/core/Text';
import {Link} from '@astryxdesign/core/Link';
import {Divider} from '@astryxdesign/core/Divider';
import {colorVars} from '@astryxdesign/core/theme/tokens.stylex';
import {themes, defaultThemeSlug} from '../../astryx-themes.js';
import {PRODUCTS, NAV, LIVE, WHATSAPP} from '../data/site';
import {ASSET, ROOT} from '../data/paths';

// Products only built in this preview link inside it; the rest open the live site.
// The single-file review preview (preview.html) routes on the hash instead of separate HTML files.
const IS_PREVIEW = typeof window !== 'undefined' && (window as unknown as {CAS_PREVIEW?: boolean}).CAS_PREVIEW === true;
export const productHref = (slug: string) => (slug === 'sfn-data-centre' ? (IS_PREVIEW ? '#sfn-data-centre' : `${ROOT}products/sfn-data-centre.html`) : `${LIVE}/products/${slug}`);
export const homeHref = () => (IS_PREVIEW ? '#home' : `${ROOT}index.html`);

const styles = stylex.create({
  megaItems: {gridColumn: '1 / -1', width: 560},
  megaFeatured: {width: 240},
  logo: {display: 'block', height: 40, width: 'auto'},
  footer: {backgroundColor: colorVars['--color-accent']},
  inner: {marginInline: 'auto', width: '100%'},
});

function Logo() {
  return <img src={`${ASSET}cas-logo.webp`} alt="CAS Pipefit logo" width={420} height={137} {...stylex.props(styles.logo)} />;
}

const FOOT_COLS: [string, [string, string][]][] = [
  ['Company', [['About CAS Pipefit', '/about'], ['Industries', '/industries'], ['Quality', '/#quality'], ['How we work', '/#how-we-work'], ['Contact', '/contact']]],
  ['Materials', [['SS 304 / 304L', '/materials/304'], ['SS 316 / 316L', '/materials/316'], ['Duplex 2205', '/materials/2205'], ['Super Duplex 2507', '/materials/2507'], ['Super Duplex UNS S32760', '/materials/s32760'], ['Alloy 625', '/materials/625'], ['Alloy C276', '/materials/c276'], ['Alloy C22', '/materials/c22'], ['Alloy 400', '/materials/400'], ['Alloy 600', '/materials/600']]],
  ['Resources', [['Weight calculator', '/resources/weight-calculator'], ['Pipe schedule chart', '/resources/pipe-schedules'], ['Flange dimensions', '/resources/flange-dimensions'], ['Compare grades', '/materials#compare']]],
];

// Footer text and links are the live site's footer, word for word.
function Footer() {
  return (
    <Section variant="transparent" padding={0} xstyle={styles.footer}>
      <MediaTheme mode="dark">
        <VStack gap={8} padding={10} maxWidth={1280} xstyle={styles.inner}>
          <Grid columns={{minWidth: 180, max: 6, repeat: 'fit'}} gap={6}>
            <VStack gap={3}>
              <Text type="body" weight="semibold">Trust is our value. Excellence is our promise.</Text>
              <Text type="supporting" color="secondary">Stainless steel piping spools, headers and engineered piping assemblies, made in Umbergaon, Gujarat.</Text>
            </VStack>
            <VStack gap={2}>
              <Text type="label">Products</Text>
              {PRODUCTS.map(p => <Link key={p.slug} href={productHref(p.slug)} color="secondary">{p.name}</Link>)}
            </VStack>
            {FOOT_COLS.map(([title, links]) => (
              <VStack key={title} gap={2}>
                <Text type="label">{title}</Text>
                {links.map(([l, h]) => <Link key={h} href={`${LIVE}${h}`} color="secondary">{l}</Link>)}
              </VStack>
            ))}
            <VStack gap={3}>
              <Text type="label">Contact</Text>
              <VStack gap={1}><Text type="supporting" weight="semibold">Works</Text><Text type="supporting" color="secondary">Plot No. 65, Survey No. 63/P1/65, Krishna Industrial Park, Sanjan–Umbergaon Road, Umbergaon, Valsad 396170, Gujarat</Text></VStack>
              <VStack gap={1}><Text type="supporting" weight="semibold">Head office</Text><Text type="supporting" color="secondary">51A, Cutch Castle, 14-B, 2nd Floor, JSS Road, Opera House, Mumbai 400004</Text></VStack>
              <HStack gap={2} wrap="wrap"><Link href="tel:+919081113301" color="secondary">+91 90811 13301</Link><Link href={WHATSAPP} color="secondary">WhatsApp</Link></HStack>
            </VStack>
          </Grid>
          <Divider />
          <HStack gap={3} wrap="wrap">
            <Text type="supporting" color="secondary">© 2026 CAS Pipefit Pvt. Ltd. · GSTIN 24AAJCC0213B2ZJ</Text>
            <Link href={`${LIVE}/privacy-policy`} color="secondary" type="supporting">Privacy Policy</Link>
            <Link href={`${LIVE}/terms`} color="secondary" type="supporting">Terms of Use</Link>
            <Text type="supporting" color="secondary">Product drawings on this site are illustrations.</Text>
          </HStack>
        </VStack>
      </MediaTheme>
    </Section>
  );
}

export function Shell({children}: {children: ReactNode}) {
  return (
    <Theme theme={themes[defaultThemeSlug]} mode="light">
      <AppShell
        variant="surface"
        height="auto"
        topNav={
          <TopNav
            label="CAS Pipefit navigation"
            heading={<TopNavHeading logo={<Logo />} logoLabel="CAS Pipefit home" headingHref={homeHref()} />}
            startContent={
              <>
                <TopNavMegaMenu
                  label="Products"
                  items={
                    <Stack xstyle={styles.megaItems}>
                      <Grid columns={2} gap={2}>
                        {PRODUCTS.map(p => (
                          <TopNavMegaMenuItem key={p.slug} title={p.name} description={p.facts.join(' · ')} href={productHref(p.slug)} />
                        ))}
                      </Grid>
                    </Stack>
                  }
                  featured={
                    <Stack xstyle={styles.megaFeatured}>
                      <TopNavMegaMenuFeaturedCard
                        title="SFN & Data Centre Piping"
                        description="Prefabricated stainless steel spools, headers, manifolds and skids for liquid cooling."
                        image={`${ASSET}mega-sfn.webp`}
                        imageAlt="SFN header with branch valves"
                        linkLabel="See SFN piping"
                        linkHref={productHref('sfn-data-centre')}
                      />
                    </Stack>
                  }
                />
                {NAV.map(n => <TopNavItem key={n.label} label={n.label} href={n.href} />)}
              </>
            }
            endContent={<Button label="Request a quotation" variant="primary" href={`${LIVE}/contact`} />}
          />
        }>
        {children}
        <Footer />
      </AppShell>
    </Theme>
  );
}
