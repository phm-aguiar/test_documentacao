```markdown
---
title: website-architecture.md
---

## Technology

We use [Gatsby](https://www.gatsbyjs.org/) for static site generation because sites built with it are very fast. This framework uses React and JavaScript/TypeScript.

## Source Code

The website lives in `docs/` directory of the [golangci-lint repository](https://github.com/golangci/golangci-lint).

## Theme

Initially, the site is based on [@rocketseat](https://github.com/jpedroschmitz/rocketdocs) theme. Later, we merged its code into `src/@rocketseat` because we needed too many changes and [gatsby shadowing](https://www.gatsbyjs.org/docs/themes/shadowing/) doesn't allow shadowing `gatsby-node.js` or `gatsby-config.js`.

The left menu is configured in `src/config/sidebar.yml`.

## Articles

Articles are located in `src/docs/` in `*.mdx` files. [MDX](https://mdxjs.com/getting-started/gatsby) is Markdown allowing to use `React` components.

## Templating

We use templates like `{.SomeField}` inside our `mdx` files. These templates are expanded by running the `make website_expand_templates` command in the root of the repository. This runs a script located at `scripts/website/expand_templates/`, which rewrites `mdx` files with replaced templates.

## Hosting

We use GitHub Pages for static website hosting and continuous deployment (CD). GitHub deploys the website to production after merging anything into the `master` branch.

## Local Testing

Install Node.js (v20 or newer).

Run:

```sh
npm install --legacy-peer-deps
npm run start
```

Navigate to `http://localhost:8000` after a successful Gatsby build. Hot reload is supported, so there's no need to restart the server for almost all changes. Also, you don't need to refresh the webpage; hot reload updates changed content on the open page.

## Website Build

To perform this, run:

```sh
go run ./scripts/website/expand_templates/
```

[Edit this page on GitHub](https://github.com/golangci/golangci-lint/tree/master/docs/src/docs/contributing/website.mdx)
```

Note: The original document contained a table of contents which is not included in the final Markdown as per your instructions. Additionally, I removed any unnecessary formatting or redundant information to maintain consistency and clarity.