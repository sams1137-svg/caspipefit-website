import {defineConfig} from 'vite';
import react from '@vitejs/plugin-react';
import stylex from '@stylexjs/unplugin';
import {resolve} from 'node:path';

export default defineConfig({
  base: './',
  plugins: [stylex.vite(), react()],
  build: {
    outDir: process.env.PREVIEW ? 'dist-preview' : 'dist',
    rollupOptions: {input: process.env.PREVIEW ? {preview: resolve(__dirname, 'preview.html')} : {home: resolve(__dirname, 'index.html'), sfn: resolve(__dirname, 'products/sfn-data-centre.html')}},
  },
});
