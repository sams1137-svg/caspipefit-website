// Site-wide content, copied word for word from the live site (site/*.py output, commit 365712b).
// Phase 2 replaces this hand copy with JSON exported from the Python data files.

export const LIVE = 'https://caspipefit.vercel.app';
export const WHATSAPP = 'https://wa.me/919081113301';
export const TAGLINE = 'Trust is our value · Excellence is our promise';

// Product order rule: SFN & Data Centre Piping first, then the About Us order.
export type Product = {slug: string; name: string; blurb: string; facts: string[]; photo?: string};
export const PRODUCTS: Product[] = [
  {slug: 'sfn-data-centre', name: 'SFN & Data Centre Piping', blurb: 'Prefabricated stainless steel spools, headers, manifolds and skids for the Secondary Fluid Network that carries coolant to racks and CDUs.', facts: ['SS 304, 316, 316L', '½" to 48"', 'Spools, headers, skids']},
  {slug: 'piping-spools', name: 'Piping Spools', blurb: 'Pipe, fittings and flanges cut, fitted, welded, checked and documented in our Umbergaon workshop, so each spool reaches your site ready to fit, bolt and go.', facts: ['½" to 48" NPS', 'Manual & orbital TIG', 'Linear checking, hydrotest on request'], photo: 'ph-piping-spool.webp'},
  {slug: 'headers-manifolds', name: 'Headers', blurb: 'Distribution and collection headers with branches, nozzles and instrument connections set out to your drawing and built as one tested piece.', facts: ['Up to 48" NPS', 'Tees, branch outlets, extruded', 'Process, utility, cooling']},
  {slug: 'nozzles', name: 'Nozzles', blurb: "Set-on and set-in nozzles with flanges, necks and reinforcement pads, fabricated to the vessel designer's data sheet and tested against it.", facts: ['½" to 48"', 'Set-on, set-in, long weld neck', 'Flanged or weld-end']},
  {slug: 'strainers', name: 'Strainers', blurb: 'Y-type, T-type and basket strainers in stainless steel and special alloys, sized to your line and rating, to keep debris away from pumps, valves and instruments.', facts: ['Y, T and basket', 'Perforated or mesh', 'Flanged or weld-end']},
  {slug: 'flanges', name: 'Flanges', blurb: 'Weld neck, slip-on, blind, lap joint, socket weld and threaded flanges to ASME and EN standards, supplied loose or welded into your spools.', facts: ['½" to 48"', '150 to 2500 (2500 up to 12") / PN 6 to PN 100', 'ASME B16.5, B16.47, EN 1092-1'], photo: 'ph-flange-trio.webp'},
  {slug: 'buttweld-fittings', name: 'Buttweld Fittings', blurb: 'Elbows, tees, reducers, caps and stub ends to ASME B16.9 and MSS SP-43, seamless or welded, to complete your spools or supply on their own.', facts: ['½" to 48"', '5S to XXS', 'ASME B16.9, MSS SP-43'], photo: 'ph-buttweld-fittings.webp'},
  {slug: 'pipes-tubes', name: 'Stainless Steel Pipes & Tubes', blurb: 'Seamless and welded pipe and tube in stainless, duplex and nickel alloys, cut to length or supplied in random lengths, to complete your spools or for your own fabrication.', facts: ['½" to 48" NPS', '5S to XXS', 'Seamless & welded']},
  {slug: 'sanitary-fittings', name: '3-A Sanitary Fittings', blurb: 'Clamp ferrules, bends, tees, reducers and clamps in polished stainless steel for food, dairy, beverage and pharmaceutical process lines.', facts: ['½" to 6" OD', 'SS 304 / 316L', '3-A, ASME BPE']},
];

export const INDUSTRIES = [
  {id: 'oil-gas', name: 'Oil & Gas', text: 'Spools, headers and strainers in duplex and super duplex for demanding hydrocarbon service.'},
  {id: 'chemical', name: 'Chemical & Petrochemical', text: 'Corrosion-resistant piping in stainless and nickel alloys for aggressive media.'},
  {id: 'pharma', name: 'Pharmaceutical & Biotech', text: 'Clean stainless piping and assemblies built to approved drawings and documented.'},
  {id: 'food', name: 'Food, Dairy & Beverage', text: 'Stainless piping and 3-A sanitary fittings for hygienic process lines.'},
  {id: 'process-epc', name: 'Process Industries & EPC', text: 'Prefabricated assemblies that cut site fabrication and keep projects on schedule.'},
  {id: 'data-centre', name: 'Data Centre Cooling', text: 'Secondary Fluid Network spools, headers, manifolds and skids for liquid cooling.'},
];

export const GRADES_TICKER = ['SS 304 / 304L', 'SS 316 / 316L', 'Duplex 2205', 'Super Duplex 2507', 'UNS S32760', 'Alloy 600', 'Alloy 625', 'Alloy 400', 'Alloy C276', 'Alloy C22', '½" to 48" pipe sizes', 'Manual & orbital TIG'];

export const MATERIALS_TABLE = [
  {id: 'aus', family: 'Austenitic stainless steel', grades: [['304 / 304L', '304'], ['316 / 316L', '316']], service: 'Pharmaceutical, food, water and general process piping'},
  {id: 'dup', family: 'Duplex stainless steel', grades: [['2205 (UNS S31803 / S32205)', '2205']], service: 'Chloride service, oil & gas and chemical plants'},
  {id: 'sdup', family: 'Super duplex stainless steel', grades: [['2507 (UNS S32750)', '2507'], ['UNS S32760', 's32760']], service: 'Seawater, offshore and highly corrosive duty'},
  {id: 'ni', family: 'Nickel alloys', grades: [['Alloy 600', '600'], ['625', '625'], ['400', '400'], ['C276', 'c276'], ['C22', 'c22']], service: 'Aggressive chemicals and high-temperature service'},
];

// Header order as on the live site: Products (mega menu), Materials, Industries, Resources, Company, Blog, Contact.
export const NAV = [
  {label: 'Materials', href: `${LIVE}/materials`},
  {label: 'Industries', href: `${LIVE}/industries`},
  {label: 'Resources', href: `${LIVE}/resources`},
  {label: 'Company', href: `${LIVE}/about`},
  {label: 'Blog', href: `${LIVE}/blog`},
  {label: 'Contact', href: `${LIVE}/contact`},
];
