---
resumo: "O texto explica como usar YAML frontmatter em notas para adicionar propriedades estruturadas, incluindo tipos de dados como texto, números, datas e listas, além de propriedades padrão e tags."
---

# Properties (Frontmatter) Reference

Properties use YAML frontmatter at the start of a note:

```yaml
summary: "Knowledge page - summary pending"
base_confidence: 0.5
lifecycle: draft
```

## Property Types

| Type | Example |
|------|---------|
| Text | `title: My Title` |
| Number | `rating: 4.5` |
| Checkbox | `completed: true` |
| Date | `date: 2024-01-15` |
| Date & Time | `due: 2024-01-15T14:30:00` |
| List | `tags: [one, two]` or YAML list |
| Links | `related: "Other Note"` |

## Default Properties

- `tags` - Note tags (searchable, shown in graph view)
- `aliases` - Alternative names for the note (used in link suggestions)
- `cssclasses` - CSS classes applied to the note in reading/editing view

## Tags

```markdown
#tag
#nested/tag
#tag-with-dashes
#tag_with_underscores
```

Tags can contain: letters (any language), numbers (not first character), underscores `_`, hyphens `-`, forward slashes `/` (for nesting).

In frontmatter:

```yaml
summary: "Knowledge page - summary pending"
base_confidence: 0.5
lifecycle: draft
```