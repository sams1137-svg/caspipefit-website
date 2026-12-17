// CAS Pipefit theme: Astryx neutral with the CAS brand navy (#012550, PANTONE 289 C) pinned
// as the accent in both colour modes, and the live site's fonts (Archivo headings, Inter body).
import {defineTheme} from '@astryxdesign/core/theme';
import {themePalette} from '@astryxdesign/core/palette';
import {neutralTheme} from '@astryxdesign/theme-neutral/built';

export const casTheme = defineTheme({
  extends: neutralTheme,
  name: 'cas',
  palette: themePalette({accent: '#012550', recipe: 'astryx-oklch-v2'}),
  typography: {
    body: {family: 'Inter', fallbacks: '-apple-system, "Segoe UI", Roboto, sans-serif'},
    heading: {family: 'Archivo', fallbacks: 'Inter, -apple-system, sans-serif'},
  },
  radius: {base: 4, multiplier: 1},
  tokens: {
    '--color-accent': ['#012550', '#012550'],
    '--color-on-accent': ['#ffffff', '#ffffff'],
    '--color-text-accent': ['#012550', '#9fb3cc'],
  },
  // On navy bands (MediaTheme dark): white primary buttons with navy text, so the brand navy stays the label colour.
  onDark: {
    tokens: {'--color-accent': '#ffffff', '--color-on-accent': '#012550', '--color-text-accent': '#ffffff'},
  },
});

export const colorModes = ['light'];
