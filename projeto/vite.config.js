import { defineConfig } from 'vite'
import { resolve } from 'node:path'
import { readFileSync } from 'node:fs'

// Flask uses Jinja2. Vite supports the static blocks and includes used here.
const jinjaTemplates = {
  name: 'cmemoria-jinja-templates',
  transformIndexHtml: {
    order: 'pre',
    handler(html) {
      if (/^{%\s*extends\s+"base\.html"\s*%}/.test(html)) {
        const block = /{%\s*block\s+(\w+)\s*%}([\s\S]*?){%\s*endblock\s*%}/g
        const overrides = new Map([...html.matchAll(block)].map(([, name, content]) => [name, content]))
        html = readFileSync(new URL('./base.html', import.meta.url), 'utf8')
          .replace(block, (_, name, fallback) => overrides.get(name) ?? fallback)
      }
      return html.replace(/{%\s*include\s+"(partials\/[a-z-]+\.html)"\s*%}/g, (_, path) =>
        readFileSync(new URL(path, import.meta.url), 'utf8').trim(),
      )
    },
  },
}

export default defineConfig({
  plugins: [jinjaTemplates],
  base: process.env.FIGMA_PUBLIC_URL ? `${process.env.FIGMA_PUBLIC_URL}/` : '/',
  build: {
    rollupOptions: {
      input: {
        inicio: resolve(process.cwd(), 'index.html'),
        sobre: resolve(process.cwd(), 'sobre.html'),
        acervo: resolve(process.cwd(), 'acervo.html'),
        periodos: resolve(process.cwd(), 'periodos.html'),
        lugares: resolve(process.cwd(), 'lugares.html'),
        pesquisadores: resolve(process.cwd(), 'pesquisadores.html'),
        visitas: resolve(process.cwd(), 'visitas.html'),
        contato: resolve(process.cwd(), 'contato.html'),
        mercado: resolve(process.cwd(), 'mercado-publico.html'),
        biblioteca: resolve(process.cwd(), 'biblioteca-municipal.html'),
        museu: resolve(process.cwd(), 'museu-nilo-pereira.html'),
        estacao: resolve(process.cwd(), 'estacao-ferroviaria.html'),
        login: resolve(process.cwd(), 'login.html'),
      },
    },
  },
  server: {
    host: process.env.FIGMA_DEV_SERVER_HOST || '0.0.0.0',
    port: parseInt(process.env.PORT || '8443'),
    strictPort: true,
  },
  preview: {
    host: process.env.FIGMA_DEV_SERVER_HOST || '0.0.0.0',
    port: parseInt(process.env.PORT || '8443'),
  },
})
