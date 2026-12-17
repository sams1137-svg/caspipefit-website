// SFN & Data Centre Piping product page, from the Astryx `product-detail` template (two columns:
// media on one side, a sticky info column on the other), followed by Section bands.
// Text is the live page, word for word.
import * as stylex from '@stylexjs/stylex';
import {VStack, HStack} from '@astryxdesign/core/Layout';
import {Grid} from '@astryxdesign/core/Grid';
import {Section} from '@astryxdesign/core/Section';
import {Text, Heading} from '@astryxdesign/core/Text';
import {Button} from '@astryxdesign/core/Button';
import {Link} from '@astryxdesign/core/Link';
import {Icon} from '@astryxdesign/core/Icon';
import {Card} from '@astryxdesign/core/Card';
import {ClickableCard} from '@astryxdesign/core/ClickableCard';
import {Token} from '@astryxdesign/core/Token';
import {Divider} from '@astryxdesign/core/Divider';
import {Breadcrumbs, BreadcrumbItem} from '@astryxdesign/core/Breadcrumbs';
import {MetadataList, MetadataListItem} from '@astryxdesign/core/MetadataList';
import {Table, proportional} from '@astryxdesign/core/Table';
import type {TableColumn} from '@astryxdesign/core/Table';
import {Collapsible, CollapsibleGroup} from '@astryxdesign/core/Collapsible';
import {List, ListItem} from '@astryxdesign/core/List';
import {Stepper, Step} from '@astryxdesign/core/Stepper';
import {Banner} from '@astryxdesign/core/Banner';
import {rtlStyles} from '@astryxdesign/core/utils';
import {ArrowRightIcon, CheckCircleIcon} from '@heroicons/react/20/solid';
import {Viewer3D} from '../islands/Viewer3D';
import {productHref, homeHref} from '../shell/Shell';
import {PRODUCTS, INDUSTRIES, LIVE, WHATSAPP} from '../data/site';
import geoSvg from '../data/sfn-geo.svg?raw';
import {ASSET, ROOT} from '../data/paths';

const styles = stylex.create({
  wrap: {marginInline: 'auto', width: '100%'},
  sticky: {position: 'sticky', top: 'var(--spacing-8)', alignSelf: 'start'},
});
const Arrow = () => <Icon icon={ArrowRightIcon} size="sm" color="inherit" xstyle={rtlStyles.mirror} />;
const check = <Icon icon={CheckCircleIcon} size="sm" color="accent" />;

function Band({children, label, variant = 'section'}: {children: React.ReactNode; label: string; variant?: 'section' | 'muted'}) {
  return (
    <Section variant={variant} padding={0} aria-label={label}>
      <VStack gap={6} paddingInline={6} paddingBlock={10} maxWidth={1200} xstyle={styles.wrap}>{children}</VStack>
    </Section>
  );
}
function Head({eyebrow, title, text}: {eyebrow: string; title: string; text?: string}) {
  return (
    <VStack gap={2} maxWidth={760}>
      <Text type="supporting" color="secondary" weight="semibold">{eyebrow.toUpperCase()}</Text>
      <Heading level={2} type="display-3">{title}</Heading>
      {text && <Text type="large" color="secondary">{text}</Text>}
    </VStack>
  );
}

type Row = {id: string; a: string; b: React.ReactNode} & Record<string, unknown>;
const twoCols = (h1: string, h2: string): TableColumn<Row>[] => [
  {key: 'a', header: h1, width: proportional(1)},
  {key: 'b', header: h2, width: proportional(2.2), renderCell: r => r.b},
];

const RANGE: Row[] = [
  {id: '1', a: 'Scope', b: 'Spools, supply and return headers, manifolds, SFN skids and equipment connections'},
  {id: '2', a: 'Grades', b: <>SS 304, SS 316, <Link href={`${LIVE}/materials/316`}>SS 316L</Link></>},
  {id: '3', a: 'Size', b: '½" to 48"'},
  {id: '4', a: 'Welding', b: 'Manual and orbital TIG with purge'},
  {id: '5', a: 'Cleanliness', b: 'Cleaned, capped and sealed for delivery'},
  {id: '6', a: 'Testing', b: 'Hydro or pneumatic test as specified'},
];
const STANDARDS: Row[] = [
  {id: '1', a: 'ASME B31.3 / B31.9', b: 'Process and building services piping'},
  {id: '2', a: 'ASME Section IX', b: 'Welding qualification'},
  {id: '3', a: 'ASTM A312', b: 'Stainless pipe'},
  {id: '4', a: 'EN 10204 3.1', b: 'Inspection certificate'},
];
const TYPES = [
  ['sfn-spools', 'SFN spools', 'Pipe runs between CDUs, rows and racks.', 'Project spec'],
  ['supply-return-headers', 'Supply & return headers', 'Main and branch headers for each hall.', 'ASME B31.3 / B31.9'],
  ['manifolds', 'Manifolds', 'Distribution manifolds with valved branches.', 'Project spec'],
  ['sfn-skids', 'SFN skids', 'Piping, headers and connections on one frame.', 'Project spec'],
  ['equipment-connections', 'Equipment connections', 'Spools to chillers, CDUs and heat exchangers.', 'Project spec'],
];
const GEOMETRY = [
  ['Supply and return headers', 'Run from the CDU along the row of racks. Sized for the total coolant flow of that row.'],
  ['Branch pitch', 'Each branch lines up with a rack position, often on a 600 mm pitch, so racks connect without site cutting.'],
  ['Isolation valves', 'One on every branch, so a rack can be serviced while the rest of the row runs.'],
  ['Vents and drains', 'Vents at the high points and drains at the low points, for filling and draining the loop.'],
  ['Cleanliness', 'Spools are cleaned, dried and capped after fabrication, because coolant loops must stay free of particles.'],
];
const MAKE = [
  ['Drawing review', 'Layouts and line lists checked against the hall design.'],
  ['Prefabrication', 'Spools and headers built and tagged in our workshop.'],
  ['Testing', 'Pressure tested and checked to drawing.'],
  ['Clean & seal', 'Cleaned, capped and sealed against contamination.'],
  ['Delivery', 'Sequenced delivery to suit installation.'],
];

export default function Sfn() {
  return (
    <VStack gap={0}>
      {/* Product hero: product-detail frame (media column + sticky info column) */}
      <Section variant="transparent" padding={0} aria-label="SFN & Data Centre Piping">
        <VStack gap={6} paddingInline={6} paddingBlock={8} maxWidth={1200} xstyle={styles.wrap}>
          <Breadcrumbs label="Breadcrumb">
            <BreadcrumbItem href={homeHref()}>Home</BreadcrumbItem>
            <BreadcrumbItem href={`${LIVE}/products`}>Products</BreadcrumbItem>
            <BreadcrumbItem isCurrent>SFN &amp; Data Centre Piping</BreadcrumbItem>
          </Breadcrumbs>
          <Grid columns={{minWidth: 340, max: 2, repeat: 'fit'}} gap={8}>
            <VStack gap={5}>
              <VStack gap={3}>
                <Text type="supporting" color="secondary" weight="semibold">MANUFACTURER · UMBERGAON, INDIA</Text>
                <Heading level={1} type="display-2" textWrap="balance">SFN piping for data centre liquid cooling</Heading>
                <Text type="large" color="secondary">
                  Prefabricated stainless steel <Link href={`${LIVE}/products/piping-spools`} type="large" display="inline">spools</Link>, <Link href={`${LIVE}/products/headers-manifolds`} type="large" display="inline">headers</Link>, manifolds and skids for the Secondary Fluid Network that carries coolant to racks and CDUs.
                </Text>
              </VStack>
              <HStack gap={3} wrap="wrap">
                <Button label="Request a quotation" variant="primary" size="lg" href={`${LIVE}/contact`} endContent={<Arrow />} />
                <Button label="See the range" variant="secondary" size="lg" href="#range" />
              </HStack>
              <Card>
                <MetadataList title="Quick spec" columns={2}>
                  <MetadataListItem label="Grades">SS 304, 316, 316L</MetadataListItem>
                  <MetadataListItem label="Size">½" to 48"</MetadataListItem>
                  <MetadataListItem label="Scope">Spools, headers, skids</MetadataListItem>
                  <MetadataListItem label="Certificate">EN 10204 3.1</MetadataListItem>
                </MetadataList>
              </Card>
            </VStack>
            <VStack gap={0} xstyle={styles.sticky}>
              <Card padding={4}>
                <Viewer3D model="sfn-data-centre" drawingSvg={geoSvg} drawingLabel="Secondary fluid network layout" />
              </Card>
            </VStack>
          </Grid>
        </VStack>
      </Section>

      <Band label="Overview">
        <Head eyebrow="Overview" title="SFN & Data Centre Piping from CAS Pipefit" />
        <Grid columns={{minWidth: 340, max: 2, repeat: 'fit'}} gap={6}>
          <Text type="large">The Secondary Fluid Network (SFN) carries treated coolant between coolant distribution units (CDUs) and the racks. It needs clean, leak-free stainless piping, delivered quickly and installed with minimal site work.</Text>
          <Text type="large" color="secondary">We prefabricate SFN spools, headers and complete skids in our workshop, test them and deliver them ready to connect, so your data hall team can install instead of fabricate.</Text>
        </Grid>
      </Band>

      <Band label="Range and specification">
        <Section variant="transparent" padding={0} id="range"><Head eyebrow="At a glance" title="Range and specification" text="The ranges below are a guide. We check each line against your specification when you send an enquiry." /></Section>
        <Card padding={0}><Table data={RANGE} columns={twoCols('Item', 'Range')} idKey="id" /></Card>
      </Band>

      <Band label="What we make">
        <Head eyebrow="Types" title="What we make" />
        <Grid columns={{minWidth: 210, max: 5, repeat: 'fit'}} gap={3}>
          {TYPES.map(([slug, name, text, std]) => (
            <ClickableCard key={slug} label={name} href={`${LIVE}/products/sfn-data-centre/${slug}`} variant="muted" height="100%">
              <VStack gap={2}>
                <Heading level={3}>{name} →</Heading>
                <Text type="body" color="secondary">{text}</Text>
                <HStack gap={1}><Token label={std} size="sm" /></HStack>
              </VStack>
            </ClickableCard>
          ))}
        </Grid>
      </Band>

      <Band label="Shape and key dimensions">
        <Head eyebrow="Geometry" title="Shape and key dimensions" />
        <Grid columns={{minWidth: 260, max: 3, repeat: 'fit'}} gap={6}>
          {GEOMETRY.map(([h, t]) => (
            <VStack key={h} gap={2}><Divider /><Heading level={3}>{h}</Heading><Text type="body" color="secondary">{t}</Text></VStack>
          ))}
        </Grid>
      </Band>

      <Band label="Grades available">
        <Head eyebrow="Materials" title="Grades available" text="Open a grade for chemistry, mechanical properties, equivalents and specifications." />
        <Grid columns={{minWidth: 280, max: 2, repeat: 'fit'}} gap={3}>
          {[['304', 'SS 304 / 304L', 'UNS S30400 / S30403'], ['316', 'SS 316 / 316L', 'UNS S31600 / S31603']].map(([slug, name, uns]) => (
            <ClickableCard key={slug} label={name} href={`${LIVE}/materials/${slug}`}>
              <VStack gap={1}>
                <Text type="supporting" color="secondary">Austenitic stainless steel</Text>
                <Heading level={3}>{name}</Heading>
                <Text type="body" color="secondary">{uns}</Text>
              </VStack>
            </ClickableCard>
          ))}
        </Grid>
      </Band>

      <Band label="Codes and standards">
        <Head eyebrow="Standards" title="Codes and standards" />
        <Card padding={0}><Table data={STANDARDS} columns={twoCols('Standard', 'Scope')} idKey="id" /></Card>
        <HStack gap={3} wrap="wrap" vAlign="center">
          <Text type="body" color="secondary">We work to the edition and the supplementary requirements named in your specification.</Text>
          <Link href={`${LIVE}/resources/weight-calculator`}>Pipe weight calculator →</Link>
        </HStack>
      </Band>

      <Band label="From your drawing to dispatch">
        <Head eyebrow="How we make it" title="From your drawing to dispatch" />
        <Stepper activeStep={MAKE.length} orientation="vertical" label="How we make it">
          {MAKE.map(([l, d], i) => <Step key={l} step={i} label={l} description={d} indicator="number" />)}
        </Stepper>
      </Band>

      <Band label="What to send us" variant="muted">
        <Grid columns={{minWidth: 340, max: 2, repeat: 'fit'}} gap={8}>
          <VStack gap={4}>
            <Head eyebrow="Enquiry" title="What to send us" text="The more of this we have, the faster and more accurate your quotation." />
            <Banner status="info" title="Detailed data on enquiry" description="Detailed catalogues, dimension tables, tolerances and drawings for your item are shared once we have your enquiry. Drawings you send us stay confidential and are used only for your quotation and order. We will sign an NDA on request." />
            <HStack gap={3} wrap="wrap">
              <Button label="Send your enquiry" variant="primary" href={`${LIVE}/contact`} endContent={<Arrow />} />
              <Button label="WhatsApp" variant="secondary" href={WHATSAPP} />
            </HStack>
          </VStack>
          <Card>
            <List density="compact">
              {['Layout drawings or line list', 'Grade and pipe specification', 'Sizes and schedules', 'Connection types', 'Test and cleanliness requirements', 'Delivery sequence and dates'].map(t => <ListItem key={t} label={t} startContent={check} />)}
            </List>
          </Card>
        </Grid>
      </Band>

      <Band label="Where it is used">
        <Head eyebrow="Industries" title="Where it is used" />
        <HStack gap={2} wrap="wrap">
          {INDUSTRIES.map(i => <Token key={i.id} label={i.name.replace('Pharmaceutical & Biotech', 'Pharmaceutical').replace('Food, Dairy & Beverage', 'Food & Dairy').replace('Process Industries & EPC', 'Process & EPC')} href={`${LIVE}/industries#${i.id}`} />)}
        </HStack>
      </Band>

      <Band label="Your questions, answered">
        <Head eyebrow="Questions" title="Your questions, answered" />
        <CollapsibleGroup type="multiple" defaultValue={['q1']}>
          <Divider />
          <Collapsible value="q1" trigger={<Heading level={3}>What is SFN?</Heading>}>
            <Text type="body">The Secondary Fluid Network is the coolant loop between the coolant distribution units and the IT racks in a liquid-cooled <Link href={`${LIVE}/industries#data-centre`}>data centre</Link>.</Text>
          </Collapsible>
          <Divider />
          <Collapsible value="q2" defaultIsOpen={false} trigger={<Heading level={3}>Why prefabricate SFN piping?</Heading>}>
            <Text type="body">Data halls are clean, busy spaces with tight schedules. Prefabricated spools and skids mean less welding in the hall and faster installation.</Text>
          </Collapsible>
          <Divider />
        </CollapsibleGroup>
      </Band>

      <Band label="More products">
        <Head eyebrow="More products" title="More products" />
        <HStack gap={2} wrap="wrap">
          {PRODUCTS.filter(p => p.slug !== 'sfn-data-centre').map(p => <Token key={p.slug} label={p.name} href={productHref(p.slug)} />)}
        </HStack>
      </Band>

      <Band label="Request a quotation">
        <Card variant="muted" padding={10}>
          <VStack gap={4} hAlign="center">
            <Heading level={2} type="display-3" justify="center">Quote for SFN &amp; Data Centre Piping: send us your list</Heading>
            <Text type="large" color="secondary" justify="center">Send your drawing or list with grade, size and quantity. We reply with a technical quotation.</Text>
            <HStack gap={3} wrap="wrap" justify="center">
              <Button label="Request a quotation" variant="primary" size="lg" href={`${LIVE}/contact`} endContent={<Arrow />} />
              <Button label="WhatsApp us" variant="secondary" size="lg" href={WHATSAPP} />
            </HStack>
          </VStack>
        </Card>
      </Band>
    </VStack>
  );
}
