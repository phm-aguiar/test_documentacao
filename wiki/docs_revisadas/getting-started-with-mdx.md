# Getting Started with MDX

> Integration guide for MDX in your project with bundler and JSX runtime.

## Quick Start

### Bundlers

- **esbuild (or Bun):** [`@mdx-js/esbuild`](https://mdxjs.com/packages/esbuild/)
- **Rollup (or Vite):** [`@mdx-js/rollup`](https://mdxjs.com/packages/rollup/)
- **webpack (or Next.js):** [`@mdx-js/loader`](https://mdxjs.com/packages/loader/)
- **Node.js:** [`@mdx-js/node-loader`](https://mdxjs.com/packages/node-loader/)
- **Core:** [`@mdx-js/mdx`](https://mdxjs.com/packages/mdx/)

### JSX Runtimes

<table>
  <thead>
    <tr>
      <th>Runtime</th>
      <th>Configuration</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>React</b></td>
      <td>Default. Optional: `@mdx-js/react`</td>
    </tr>
    <tr>
      <td><b>Preact</b></td>
      <td>`jsxImportSource: 'preact'`</td>
    </tr>
    <tr>
      <td><b>Vue</b></td>
      <td>`jsxImportSource: 'vue'`</td>
    </tr>
    <tr>
      <td><b>Solid</b></td>
      <td>`jsxImportSource: 'solid-js/h'`</td>
    </tr>
    <tr>
      <td><b>Svelte</b></td>
      <td>`jsxImportSource: 'svelte-jsx'`</td>
    </tr>
    <tr>
      <td><b>Emotion</b></td>
      <td>`jsxImportSource: '@emotion/react'`</td>
    </tr>
  </tbody>
</table>

### Editors

- **VS Code:** [`mdx-js/mdx-analyzer`](https://github.com/mdx-js/mdx-analyzer)
- **Vim:** [`jxnblk/vim-mdx-js`](https://github.com/jxnblk/vim-mdx-js)
- **Sublime:** [`jonsuh/mdx-sublime`](https://github.com/jonsuh/mdx-sublime)
- **IntelliJ/WebStorm:** [`JetBrains/mdx-intellij-plugin`](https://github.com/JetBrains/intellij-plugins/tree/master/mdx)

### Types

```bash
npm install @types/mdx
```

```ts
import Post from './post.mdx' // Post is typed
```

## Integrations

### Vite

```js
import mdx from '@mdx-js/rollup'
import {defineConfig} from 'vite'

const viteConfig = defineConfig({
  plugins: [mdx({/* jsxImportSource: …, otherOptions… */})]
})
```

> If you use `@vitejs/plugin-react`, force `@mdx-js/rollup` to run in `pre`:
> `{enforce: 'pre', ...mdx({/* … */})}`

### Next.js

```js
import nextMdx from '@next/mdx'
const withMdx = nextMdx({extension: /\.mdx?$/, options: {/* … */}})
const nextConfig = withMdx({pageExtensions: ['md', 'mdx', 'tsx', 'ts', 'jsx', 'js']})
```

### Security

MDX is a programming language. Don't let random people from the internet write MDX for you. Use `<iframe>` with `sandbox`, Docker, or `vm2` for Node.js.