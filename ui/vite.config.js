// The screens of the app (React + shadcn/ui). Writes ../src/ui.js and ../src/ui.css, which build.py puts in the game.
// Only needed when something in ui/ changes: cd ui && npm install && npm run build && cd .. && python3 build.py
import {defineConfig} from 'vite';import react from '@vitejs/plugin-react';import tw from '@tailwindcss/vite';import path from 'path';
export default defineConfig({plugins:[react(),tw()],define:{'process.env.NODE_ENV':'"production"'},resolve:{alias:{'@':path.resolve(import.meta.dirname,'src')}},
 build:{outDir:'../src',emptyOutDir:false,copyPublicDir:false,cssCodeSplit:false,lib:{entry:'src/main.tsx',name:'UI',formats:['iife'],fileName:()=>'ui.js',cssFileName:'ui'},rollupOptions:{external:[/^img\//]}}});
