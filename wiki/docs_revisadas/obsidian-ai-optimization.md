# Obsidian Optimization for AI

> Engineering strategies to transform Obsidian vaults into optimized knowledge bases for LLMs and RAG.

## Key Recommendations

| # | Recommendation | Our status |
|---|---|---|
| 1 | **Heading-aware chunking** — break by `##`, not char count | ✅ `chunker.py` |
| 2 | **Atomicity** — 1 note = 1 concept | ✅ 892 chars/chunk avg |
| 3 | **Standardized YAML frontmatter** — snake_case, no nesting | ⚠️ 34 docs without it |
| 4 | **Hybrid search** — BM25 (lexical) + embeddings (semantic) | ❌ Only cosine |
| 5 | **Adaptive thresholds** — 0.50 queries, 0.70 cross-links | ⚠️ Fixed |
| 6 | **Local models** — nomic-embed-text, bge-m3, Ollama | ⚠️ all-MiniLM |
| 7 | **sqlite-vec** — native vector extension for SQLite | ⚠️ Manual BLOB |
| 8 | **MCP / Agentic RAG** — agents that read and write to the wiki | ❌ |

## Direct Quotes

> "The supreme architecture for dense vaults: Hybrid Search, combining lexical search (BM25) with vector mapping."

> "The 'golden zone': chunk_size of 2000 characters (~500 tokens), overlap of 400 characters (100 tokens)."

> "Heading-aware chunking treats headers as ontological taxonomy declarers, not mere formatting."

> "The Golden Rule: textual and metadata data must coexist in the same file. Any dissociation introduces synchronization failures."

## Gaps in 42_Framework

1. **Hybrid search** — greater potential gain. BM25 for exact terms (code, stack traces) + cosine for concepts
2. **34 docs without frontmatter** — invisible to tag search, no tier
3. **Thresholds** — queries could use 0.50 (more permissive), cross-links 0.70 (more rigorous)