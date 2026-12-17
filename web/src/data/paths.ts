// Built bundles sit in <site root>/assets/, next to the copied public assets, so both
// URLs resolve from this module's own URL on any page depth and on any host.
export const ASSET = new URL('./', import.meta.url).href;
export const ROOT = new URL('../', import.meta.url).href;
