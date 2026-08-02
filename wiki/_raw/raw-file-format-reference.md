---
resumo: "O formato de arquivo `_raw/` é especificado para arquivos escritos pelo `wiki-capture` em modo rápido e é promovido por `/wiki-ingest`. Ele inclui frontmatter, um bloco de encontro para bugs e correções, gotchas e quirks da API, e como lidar com várias descobertas relacionadas em um único arquivo."
---

# Raw File Format Reference

Full specification for `_raw/` files written by `wiki-capture` (quick mode).
These files are designed to be promoted by `/wiki-ingest`.

## Frontmatter

```yaml
```

## Body: Finding Block

For bugs and fixes:

```markdown
## <Finding Title>

**Problem:** <what was non-obvious or broken — be specific about the symptom>

**Root cause:** <why it happened — the underlying mechanism, not just the error message>

**Fix:**
```<lang>
// ❌ before
// ✅ after
```

**Confirmed by:** <build pass / test pass / live app / error disappeared>
```

For gotchas and API quirks (no traditional bug/fix arc):

```markdown
## <Gotcha Title>

**Behavior:** <what surprised the user>

**Explanation:** <why it works this way>

**Workaround / Pattern:** <what to do instead>

**Confirmed by:** <how it was validated>
```

Omit sections that have nothing to say. Add a `**Notes:**` block at the end for caveats,
related edge cases, or follow-up questions.

## Multiple Findings in One File

When several related findings belong to the same topic cluster, place them sequentially
in the body — each as its own finding block with a `##` heading. Use a short intro paragraph
before the first block to explain what ties them together.

```markdown
# Swift 6 Concurrency Gotchas

Findings from migrating an iOS app to strict concurrency checking. All confirmed during
the build phase.

## Actor reentrancy in async forEach

**Problem:** ...

## MainActor isolation not inferred on @Observable

**Problem:** ...
```