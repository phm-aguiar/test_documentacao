# Extending MDX

> How to transform MDX content with plugins across the three compilation stages: remark (Markdown AST), rehype (HTML AST) and recma (JS AST).

## Extension Points

1. **Compiler Options** — see API in `@mdx-js/mdx`
2. **Plugins** in three stages:
   - `remarkPlugins` — transform the markdown tree (MD AST)
   - `rehypePlugins` — transform the HTML tree (HAST)
   - `recmaPlugins` — transform the JavaScript tree (ESTree)
3. **Components** — passed, defined or imported at runtime

## MDX-specific Plugins

### Remark

- [`remark-directive-mdx`](https://github.com/re-xyr/remark-directive-mdx) — directives → JSX
- [`remark-mdx-chartjs`](https://github.com/pangelani/remark-mdx-chartjs) — code blocks → charts
- [`remark-mdx-frontmatter`](https://github.com/remcohaszing/remark-mdx-frontmatter) — frontmatter → exports
- [`remark-mdx-math-enhanced`](https://github.com/goodproblems/remark-mdx-math-enhanced) — math with JS
- [`remark-mdx-remove-esm`](https://github.com/ipikuka/remark-mdx-remove-esm) — remove import/export
- [`remark-mdx-remove-expressions`](https://github.com/ipikuka/remark-mdx-remove-expressions) — remove expressions

### Rehype

- [`rehype-mdx-code-props`](https://github.com/remcohaszing/rehype-mdx-code-props) — code meta → JSX props
- [`rehype-mdx-import-media`](https://github.com/remcohaszing/rehype-mdx-import-media) — media sources → imports
- [`rehype-mdx-title`](https://github.com/remcohaszing/rehype-mdx-title) — exposes title as string
- [`rehype-mdx-toc`](https://github.com/boning-w/rehype-mdx-toc) — exports TOC as data

### Recma

- [`recma-export-filepath`](https://github.com/remcohaszing/recma-export-filepath) — exports filepath
- [`recma-mdx-change-props`](https://github.com/ipikuka/recma-mdx-change-props) — `_props` param
- [`recma-mdx-displayname`](https://github.com/domdomegg/recma-mdx-displayname) — displayName for MDXContent
- [`recma-mdx-escape-missing-components`](https://github.com/ipikuka/recma-mdx-escape-missing-components) — default null for missing
- [`recma-mdx-is-mdx-component`](https://github.com/remcohaszing/recma-mdx-is-mdx-component) — flag isMdxComponent
- [`recma-nextjs-static-props`](https://github.com/remcohaszing/recma-nextjs-static-props) — getStaticProps
- [`recma-module-to-function`](https://github.com/remcohaszing/recma-module-to-function) — module → function body

## Using Plugins

```ts
import {compile} from '@mdx-js/mdx'
import remarkGfm from 'remark-gfm'
import rehypeKatex from 'rehype-katex'

// A single plugin:
await compile(file, {remarkPlugins: [remarkGfm]})

// Plugin with options:
await compile(file, {remarkPlugins: remarkGfm, {singleTilde: false}})

// remark + rehype:
await compile(file, {rehypePlugins: [rehypeKatex], remarkPlugins: [remarkMath]})
```

## Creating Plugins

Creating plugins for MDX is similar to creating remark/rehype/recma plugins.
See [unifiedjs.com/learn/](https://unifiedjs.com/learn/). For MDX-specific parts,
read the [Architecture of `@mdx-js/mdx`](https://mdxjs.com/packages/mdx/#architecture).