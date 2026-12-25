import { defineConfig } from 'vite';
export default defineConfig({ base: './', server: { port: 5220, strictPort: true }, build: { chunkSizeWarningLimit: 1500 } });
