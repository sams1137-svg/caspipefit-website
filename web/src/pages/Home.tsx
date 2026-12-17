// Homepage. Hero from the Astryx `side-gallery` template (copy column against a media column),
// product grid from GridGalleryExample, sections from Section. Text is the live homepage, word for word.
import {Fragment, useEffect, useState} from 'react';
import * as stylex from '@stylexjs/stylex';
import {MediaTheme} from '@astryxdesign/core/theme';
import {VStack, HStack} from '@astryxdesign/core/Layout';
import {Grid} from '@astryxdesign/core/Grid';
import {Section} from '@astryxdesign/core/Section';
import {Text, Heading} from '@astryxdesign/core/Text';
import {Button} from '@astryxdesign/core/Button';
import {Link} from '@astryxdesign/core/Link';
import {Icon} from '@astryxdesign/core/Icon';
import {Card} from '@astryxdesign/core/Card';
import {ClickableCard} from '@astryxdesign/core/ClickableCard';
import {AspectRatio} from '@astryxdesign/core/AspectRatio';
import {Token} from '@astryxdesign/core/Token';
import {Divider} from '@astryxdesign/core/Divider';
import {List, ListItem} from '@astryxdesign/core/List';
import {Table, proportional} from '@astryxdesign/core/Table';
import type {TableColumn} from '@astryxdesign/core/Table';
import {Stepper, Step} from '@astryxdesign/core/Stepper';
import {rtlStyles} from '@astryxdesign/core/utils';
import {ArrowRightIcon, CheckCircleIcon} from '@heroicons/react/20/solid';
import {colorVars} from '@astryxdesign/core/theme/tokens.stylex';
import {HeroVideo} from '../islands/HeroVideo';
import {productHref} from '../shell/Shell';
import {PRODUCTS, INDUSTRIES, GRADES_TICKER, MATERIALS_TABLE, LIVE, WHATSAPP, TAGLINE} from '../data/site';
import {ASSET, ROOT} from '../data/paths';

const styles = stylex.create({
  navy: {backgroundColor: colorVars['--color-accent']},
  wrap: {marginInline: 'auto', width: '100%'},
  photo: {width: '100%', height: '100%', objectFit: 'cover'},
});

const Arrow = () => <Icon icon={ArrowRightIcon} size="sm" color="inherit" xstyle={rtlStyles.mirror} />;

function Band({children, isNavy, label, id}: {children: React.ReactNode; isNavy?: boolean; label?: string; id?: string}) {
  const inner = <VStack gap={8} paddingInline={6} paddingBlock={10} maxWidth={1200} xstyle={styles.wrap}>{children}</VStack>;
  return (
    <Section variant={isNavy ? 'transparent' : 'section'} padding={0} xstyle={isNavy ? styles.navy : undefined} aria-label={label} id={id}>
      {isNavy ? <MediaTheme mode="dark">{inner}</MediaTheme> : inner}
    </Section>
  );
}

function SectionHead({eyebrow, title, text, end}: {eyebrow: string; title: string; text?: string; end?: React.ReactNode}) {
  return (
    <HStack gap={6} vAlign="end" wrap="wrap" justify="between">
      <VStack gap={2} maxWidth={720}>
        <Text type="supporting" color="secondary" weight="semibold">{eyebrow.toUpperCase()}</Text>
        <Heading level={2} type="display-3">{title}</Heading>
        {text && <Text type="large" color="secondary">{text}</Text>}
      </VStack>
      {end}
    </HStack>
  );
}

function Hero() {
  return (
    <Band isNavy label="Introduction">
      <Grid columns={{minWidth: 360, max: 2, repeat: 'fit'}} gap={8} align="center">
        <VStack gap={6} vAlign="center">
          <VStack gap={3}>
            <Text type="supporting" color="secondary" weight="semibold">{TAGLINE.toUpperCase()}</Text>
            <Heading level={1} type="display-2" textWrap="balance">Built on experience. Driven by engineering. Defined by precision.</Heading>
            <Text type="large" color="secondary">
              CAS Pipefit turns your drawings into inspection-ready <Link href={`${LIVE}/products/piping-spools`} type="large" color="inherit" display="inline">piping spools</Link>,{' '}
              <Link href={`${LIVE}/products/headers-manifolds`} type="large" color="inherit" display="inline">headers</Link> and assemblies in stainless steel, duplex and{' '}
              <Link href={`${LIVE}/materials`} type="large" color="inherit" display="inline">nickel alloys</Link>, for <Link href={`${LIVE}/industries#oil-gas`} type="large" color="inherit" display="inline">oil &amp; gas</Link>, chemical,{' '}
              <Link href={`${LIVE}/industries#pharma`} type="large" color="inherit" display="inline">pharmaceutical</Link>, food and <Link href={`${LIVE}/industries#data-centre`} type="large" color="inherit" display="inline">data centre</Link> projects.
            </Text>
          </VStack>
          <HStack gap={3} wrap="wrap">
            <Button label="Request a quotation" variant="primary" size="lg" href={`${LIVE}/contact`} endContent={<Arrow />} />
            <Button label="Explore products" variant="secondary" size="lg" href="#products" />
          </HStack>
          <VStack gap={4}>
            <Divider />
            <Grid columns={{minWidth: 140, max: 4, repeat: 'fit'}} gap={4}>
              {[['EN 10204 3.1', 'Certificates with every dispatch'], ['Linear checking', 'Dimensions verified to drawing'], ['40+ years', 'Collective industry experience'], ['Made in Umbergaon', 'Valsad, Gujarat, India']].map(([v, l]) => (
                <VStack key={v} gap={0}>
                  <Text type="body" weight="bold">{v}</Text>
                  <Text type="supporting" color="secondary">{l}</Text>
                </VStack>
              ))}
            </Grid>
          </VStack>
        </VStack>
        <HeroVideo />
      </Grid>
    </Band>
  );
}

function Grades() {
  return (
    <Section variant="muted" padding={4} aria-label="Grades">
      <HStack gap={2} wrap="wrap" hAlign="center" justify="center">
        <Text type="label" color="secondary">Grades · fully documented</Text>
        {GRADES_TICKER.map(g => <Token key={g} label={g} size="sm" />)}
      </HStack>
    </Section>
  );
}

function Products() {
  return (
    <Band label="Products" id="products">
      <SectionHead eyebrow="Portfolio" title="Piping products, made to your drawing" text="From a single spool to a complete prefabricated assembly, every piece is fabricated, checked and documented in our own facility." />
      <Grid columns={{minWidth: 280, max: 3, repeat: 'fit'}} gap={4}>
        {PRODUCTS.filter(p => p.photo).map(p => (
          <ClickableCard key={p.slug} label={p.name} href={productHref(p.slug)} padding={0}>
            <AspectRatio ratio={4 / 3}>
              <img src={`${ASSET}${p.photo}`} alt={p.name} {...stylex.props(styles.photo)} />
            </AspectRatio>
          </ClickableCard>
        ))}
      </Grid>
      <Grid columns={{minWidth: 280, max: 3, repeat: 'fill'}} gap={4}>
        {PRODUCTS.map(p => (
          <ClickableCard key={p.slug} label={p.name} href={productHref(p.slug)} padding={5} height="100%">
            <VStack gap={3}>
              <Heading level={3}>{p.name} →</Heading>
              <Text type="body" color="secondary">{p.blurb}</Text>
              <HStack gap={1} wrap="wrap">{p.facts.map(f => <Token key={f} label={f} size="sm" />)}</HStack>
            </VStack>
          </ClickableCard>
        ))}
      </Grid>
    </Band>
  );
}

function Industries() {
  return (
    <Band label="Industries">
      <SectionHead eyebrow="Industries" title="Serving every industry that runs on pipe" text="The same fabrication discipline, applied to the service conditions of each sector." end={<Button label="All industries" variant="secondary" href={`${LIVE}/industries`} endContent={<Arrow />} />} />
      <Grid columns={{minWidth: 300, max: 3, repeat: 'fit'}} gap={4}>
        {INDUSTRIES.map(i => (
          <ClickableCard key={i.id} label={i.name} href={`${LIVE}/industries#${i.id}`} variant="muted">
            <VStack gap={2}>
              <Heading level={3}>{i.name}</Heading>
              <Text type="body" color="secondary">{i.text}</Text>
            </VStack>
          </ClickableCard>
        ))}
      </Grid>
    </Band>
  );
}

type MatRow = (typeof MATERIALS_TABLE)[number] & Record<string, unknown>;
const matColumns: TableColumn<MatRow>[] = [
  {key: 'family', header: 'Family', width: proportional(1)},
  {key: 'grades', header: 'Grades', width: proportional(1.3), renderCell: r => (
    <Text type="body">{r.grades.map(([label, slug], i) => <Fragment key={slug}>{i > 0 && ', '}<Link href={`${LIVE}/materials/${slug}`} display="inline">{label}</Link></Fragment>)}</Text>
  )},
  {key: 'service', header: 'Typical service', width: proportional(1.5)},
];

function Materials() {
  return (
    <Band label="Materials">
      <SectionHead eyebrow="Materials" title="Grades we fabricate" text="Stainless, duplex and nickel alloy grades, selected for the service your line will see." />
      <Card padding={0}>
        <Table data={MATERIALS_TABLE as MatRow[]} columns={matColumns} idKey="id" verticalAlign="top" />
      </Card>
    </Band>
  );
}

const check = <Icon icon={CheckCircleIcon} size="sm" color="accent" />;

function Workshop() {
  return (
    <Band label="Workshop, not site">
      <Grid columns={{minWidth: 340, max: 2, repeat: 'fit'}} gap={8}>
        <VStack gap={4}>
          <SectionHead eyebrow="Manufacturing" title="Engineered to fit. Ready to connect." />
          <Text type="large" color="secondary">We manufacture prefabricated piping assemblies to approved project drawings and specifications. They arrive ready for site fit-up, bolting and connection, with minimal additional fabrication wherever the design permits.</Text>
          <List density="compact">
            {['Less on-site welding and fabrication', 'Simpler installation and better coordination between trades', 'Faster project execution'].map(t => <ListItem key={t} label={t} startContent={check} />)}
          </List>
        </VStack>
        <VStack gap={4}>
          <SectionHead eyebrow="Workshop, not site" title="Done in our workshop. Ready to install at yours." />
          <Text type="body" color="secondary">Fabricating at site means welders and fitters on your premises, safety costs for every person and contractors to manage. Your team ends up managing people instead of managing the project. We keep as much of the work as possible away from your site.</Text>
          <Grid columns={2} gap={3}>
            <Card variant="muted">
              <VStack gap={2}>
                <Heading level={3}>At your site</Heading>
                {['Welders & fitters on your site', 'Safety costs for every person', 'Contractors to manage'].map(t => <Text key={t} type="body" color="secondary">{t}</Text>)}
              </VStack>
            </Card>
            <Card>
              <VStack gap={2}>
                <Heading level={3}>With CAS Pipefit</Heading>
                {['Fewer people at site', 'Less safety risk', 'Spools ready to install: just fit, bolt & go'].map(t => <Text key={t} type="body">{t}</Text>)}
              </VStack>
            </Card>
          </Grid>
        </VStack>
      </Grid>
      <Grid columns={{minWidth: 220, max: 4, repeat: 'fit'}} gap={4}>
        {[['We study your drawing', 'and understand exactly what you need'], ['Fabricate in our workshop', 'under controlled conditions'], ['Inspect every spool', 'hydrotest whenever you require it'], ['Your approval', 'before dispatch']].map(([a, b], i) => (
          <VStack key={a} gap={1}>
            <Text type="supporting" color="accent" weight="bold">{String(i + 1).padStart(2, '0')}</Text>
            <Text type="body" weight="semibold">{a}</Text>
            <Text type="supporting" color="secondary">{b}</Text>
          </VStack>
        ))}
      </Grid>
      <Text type="large" weight="semibold">Spools reach your site Ready to install. Just fit, bolt &amp; go.</Text>
    </Band>
  );
}

function TitledGrid({eyebrow, title, text, items}: {eyebrow: string; title: string; text?: string; items: [string, string][]}) {
  return (
    <Band label={eyebrow}>
      <SectionHead eyebrow={eyebrow} title={title} text={text} />
      <Grid columns={{minWidth: 240, max: 4, repeat: 'fit'}} gap={6}>
        {items.map(([h, t]) => (
          <VStack key={h} gap={2}>
            <Divider />
            <Heading level={3}>{h}</Heading>
            <Text type="body" color="secondary">{t}</Text>
          </VStack>
        ))}
      </Grid>
    </Band>
  );
}

const STEPS = [
  ['Share your requirement', 'Material grade, size, standard and quantity, through our enquiry form, email or WhatsApp.'],
  ['Technical quotation', 'A clear offer confirming specification, scope of supply and test certification.'],
  ['Fabrication & testing', 'Fabricated at our Umargam facility to the specified standard and tested against it.'],
  ['Dispatch with documents', 'Delivered with EN 10204 3.1 certificates and complete documentation.'],
];

function HowWeWork() {
  const [active, setActive] = useState(0);
  const [isPaused, setIsPaused] = useState(false);
  useEffect(() => {
    if (isPaused || window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) return;
    const t = setInterval(() => setActive(a => (a + 1) % STEPS.length), 3500);
    return () => clearInterval(t);
  }, [isPaused]);
  return (
    <Band isNavy label="How we work">
      <SectionHead eyebrow="How we work" title="From enquiry to dispatch in four steps" />
      <Stepper activeStep={active} orientation="horizontal" indicatorPosition="on-track" onStepClick={s => { setActive(s); setIsPaused(true); }} label="How we work">
        {STEPS.map(([l], i) => <Step key={l} step={i} label={l} indicator="number" />)}
      </Stepper>
      <Card variant="transparent" padding={0}>
        <VStack gap={2} maxWidth={640}>
          <Text type="supporting" color="secondary" weight="semibold">STEP {String(active + 1).padStart(2, '0')} OF 04</Text>
          <Heading level={3}>{STEPS[active][0]}</Heading>
          <Text type="large" color="secondary">{STEPS[active][1]}</Text>
        </VStack>
      </Card>
      <HStack gap={3} wrap="wrap">
        <Button label="Send your specification" variant="primary" href={`${LIVE}/contact`} endContent={<Arrow />} />
        <Button label="or WhatsApp us" variant="secondary" href={WHATSAPP} />
      </HStack>
    </Band>
  );
}

function Cta() {
  return (
    <Band label="Request a quotation">
      <Card variant="muted" padding={10}>
        <VStack gap={4} hAlign="center">
          <Heading level={2} type="display-3" justify="center">Have a drawing or a line list?</Heading>
          <Text type="large" color="secondary" justify="center">Send it to us with grade, size and quantity. We will come back with a clear technical quotation.</Text>
          <HStack gap={3} wrap="wrap" justify="center">
            <Button label="Request a quotation" variant="primary" size="lg" href={`${LIVE}/contact`} endContent={<Arrow />} />
            <Button label="WhatsApp us" variant="secondary" size="lg" href={WHATSAPP} />
          </HStack>
        </VStack>
      </Card>
    </Band>
  );
}

export default function Home() {
  return (
    <VStack gap={0}>
      <Hero />
      <Grades />
      <Products />
      <Industries />
      <Materials />
      <Workshop />
      <TitledGrid eyebrow="Capabilities" title="What we do under one roof" items={[
        ['Precision fabrication', 'Spools, headers, nozzles and strainers cut, fitted and welded to your drawings.'],
        ['TIG & orbital welding', 'Manual TIG and orbital TIG, chosen to suit the application and material.'],
        ['Linear checking', 'Dimensions and alignment verified against approved drawings before release.'],
        ['Prefabrication & assembly', 'Complete assemblies and skids built in a controlled facility, not on site.'],
      ]} />
      <TitledGrid eyebrow="Quality" title="Quality is built in, not inspected in" text="We verify materials, control dimensions, monitor welding quality, and inspect and test at the relevant stages of production. Every dispatch carries complete documentation." items={[
        ['EN 10204 3.1', 'Inspection certificates with every delivery.'],
        ['Material traceability', 'Materials verified and traced from mill certificate to finished spool.'],
        ['Inspection & NDT', "Inspection and non-destructive testing to the project's requirements."],
        ['Linear checking', 'Dimensional and alignment checks against approved drawings.'],
      ]} />
      <HowWeWork />
      <TitledGrid eyebrow="Why CAS" title="One partner, from product to assembly" items={[
        ['Single-point coordination', 'Products, fabrication and assembly from one manufacturing partner instead of several suppliers.'],
        ['Shorter lead times', 'Material, fabrication and assembly are planned together, which keeps project schedules tight.'],
        ['Site-ready delivery', 'Prefabricated assemblies reduce fabrication at site and make installation smoother.'],
      ]} />
      <Cta />
    </VStack>
  );
}
