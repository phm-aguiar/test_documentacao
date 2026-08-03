# What is MDX?

> MDX allows you to use JSX in your markdown content. You can import components, such as interactive charts or alerts, and embed them within your content.

MDX is a format that combines markdown with JSX. Example:

```mdx
# Hello, world!

<div className="note">
  > Some notable things in a block quote!
</div>
```

The heading and the block quote are markdown; the HTML-like tags are JSX.

## MDX Syntax

### Markdown

MDX supports standard markdown ([CommonMark](https://commonmark.org/)): headings, block quotes, lists, code, links, images, emphasis, strong, inline code.

**Limitations of markdown in MDX:**
- Indented code **does not work** — use fenced code blocks
- Autolinks **do not work** — use `[text](url)`
- HTML **does not work** — replaced by JSX (`<img>` → `<img />`)
- Unescaped `<` and `{` need escaping: `\<` or `\{`

### JSX

JSX is a JavaScript extension that looks like HTML but allows using reusable components. MDX supports JSX syntax:

```mdx
<h1>Heading!</h1>
<abbr title="HyperText Markup Language">HTML</abbr>
<MyComponent id="123" />
```

Components need to be defined — imported, local, or passed via props.

### Expressions

JavaScript expressions inside `{}`:

```mdx
Two 🍰 is: {Math.PI * 2}

{/* A comment! */}
```

### ESM (Import/Export)

MDX supports `import` and `export` from JavaScript:

```mdx
import {External} from './some/place.js'
export const pi = 3.14
```

### Interleaving

Markdown inline works inside JSX if text and tags are on the same line. Markdown blocks **do not** work if the open/close tag pair is in different lines of distinct blocks.