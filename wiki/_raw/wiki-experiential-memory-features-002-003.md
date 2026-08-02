---
resumo: "O Wiki Experiential Memory transforma a wiki Obsidian em uma memória experiencial viva, oferecendo indexação semântica de chunks e recuperação contextual. Ele utiliza algoritmos como cosine similarity e BM25 para melhorar a precisão da busca."
---

# Wiki Experiential Memory — Features 002 & 003

> Transforma a wiki Obsidian de documentação estática em **memória experiencial viva**: indexação semântica de chunks, retrieval contextual (cosine-only + híbrido BM25+cosine), hint scoring automático com feedback loop, normalização de frontmatter, e distillation periódica. Inspirado no Experiential Memory do A-MapReduce (Chen et al., 2026).

base_confidence: 0.5
lifecycle: draft

## 2. API de Índice

### 2.1 `index` — Indexação Completa

```bash
claude wiki index --full [--dry-run] [--wiki-dir PATH]
```

**Fluxo interno:**

```python
from chunker import chunk_markdown
from store import create_tables, insert_chunk
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

for md_path in wiki_dir.rglob("*.md"):
    content = md_path.read_text()
    chunks = chunk_markdown(content, str(md_path.relative_to(wiki_dir)))
    for chunk in chunks:
        embedding_bytes = model.encode(chunk["content"]).tobytes()
        insert_chunk(chunk, embedding_bytes)
```

**Relatório de saída esperado:**
```
Carregando modelo 'all-MiniLM-L6-v2' ... OK
Indexando 84 arquivo(s) .md em /home/user/Projetos/42_Framework/wiki
base_confidence: 0.5
lifecycle: draft

## 3. Modelo de Embedding: `all-MiniLM-L6-v2`

### 3.1 Especificações Técnicas

| Propriedade | Valor |
|---|---|
| **Nome** | `sentence-transformers/all-MiniLM-L6-v2` |
| **Dimensões** | 384 |
| **Tamanho em disco** | ~23 MB |
| **Hardware** | CPU (sem GPU necessária) |
| **Dependência** | `pip install sentence-transformers` |
| **API Key** | Nenhuma (modelo local) |
| **Armazenamento por chunk** | 384 × 4 bytes (float32) = 1.5 KB |
| **500 chunks** | ~750 KB de embeddings |
| **2000 chunks** | ~3 MB de embeddings |

### 3.2 Justificativa (ADR-001)

| Critério | all-MiniLM-L6-v2 | Alternativa rejeitada (multilingual-e5-small) |
|---|---|---|
| **Validação prévia** | ✅ Mesmo modelo usado no A-MapReduce | ❌ Não validado no contexto de wide search |
| **Tamanho** | 23 MB | 118 MB (5× maior) |
| **Setup** | Zero configuração | Requer prefixos `"query:"` / `"passage:"` |
| **Dimensões** | 384d → 1.5 KB/chunk | 384d também, mas download 5× maior |
| **Cobertura pt-BR** | Razoável via transfer learning (línguas indo-europeias) | Nativa, mas sobrekill para wiki bilíngue |

### 3.3 Carregamento e Uso

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

# Embedding de um chunk
embedding = model.encode("texto do chunk", convert_to_numpy=True)
# Retorna: numpy.ndarray de shape (384,) dtype=float32

# Serialização para SQLite
embedding_bytes = embedding.tobytes()  # 1536 bytes

# Desserialização
import numpy as np
embedding_restored = np.frombuffer(embedding_bytes, dtype=np.float32)
```

### 3.4 Fallback sem NumPy

Se `numpy` não estiver disponível, `search.py` e `cluster.py` implementam fallback em Python puro:

```python
# Deserialização manual (4 bytes por float32)
import struct
floats = [struct.unpack('f', blob[i:i+4])[0] for i in range(0, len(blob), 4)]

# Cosine similarity manual
dot = sum(x * y for x, y in zip(a, b))
norm_a = math.sqrt(sum(x * x for x in a))
norm_b = math.sqrt(sum(y * y for y in b))
similarity = dot / (norm_a * norm_b)
```

base_confidence: 0.5
lifecycle: draft

## 5. Métricas e Thresholds

### 5.1 Critérios de Sucesso (Spec)

| # | Métrica | Baseline | Alvo | Método |
|---|---|---|---|---|
| 1 | **Retrieval quality** | N/A | ≥ 80% top-3 chunks relevantes | LLM-judge em 20 consultas |
| 2 | **Index coverage** | 0% | 100% docs `wiki/` indexados | `COUNT(DISTINCT source)` vs `find wiki/ -name '*.md' \| wc -l` |
| 3 | **Token reduction** | generate-tasks sem hints | -30% tokens na geração de G₀ | Contar tokens antes/depois em 5 features |
| 4 | **Score convergence** | Scores neutros (0.5) | Top-5 hints estáveis após 5 features (σ < 0.1) | Track scores ao longo de features |
| 5 | **Distillation efficacy** | Pré-distillation | -30% chunks pós-distillation | `COUNT(*)` antes/depois |
| 6 | **Index speed** | N/A | Index completo < 30s | `time claude wiki index --full` |
| 7 | **Query speed** | N/A | Retrieval top-5 < 1s | `time claude wiki query --semantic "..."` |

### 5.2 Thresholds Operacionais

| Parâmetro | Valor | Descrição |
|---|---|---|
| `MAX_CHUNK_SIZE` | 4096 chars | Chunks maiores são subdivididos por parágrafos |
| `MIN_CHUNK_SIZE` | 50 chars | Chunks menores são ignorados (títulos soltos, linhas em branco) |
| `MIN_CHUNKS_FOR_DISTILL` | 30 | Abaixo disso, distillation é no-op com warning |
| `COSINE_DUPLICATE_THRESHOLD` | 0.95 | Chunks com cosine > threshold são considerados redundantes |
| `SCORE_INITIAL` | 0.5 | Score neutro para novos chunks |
| `SCORE_FLOOR` | 0.1 | Score mínimo (decay nunca zera) |
| `SCORE_CEILING` | 1.0 | Score máximo (capped) |
| `DECAY_AMOUNT` | 0.01 | Penalidade por inatividade (N features sem uso) |
| `INACTIVITY_THRESHOLD` | 5 | Quantos chunks mais recentes são imunes ao decay |
| `FEEDBACK_DELTA_SCALE` | 0.2 | Fator de ajuste fino: delta = (u - 0.5) × 0.2 (máx ±0.10) |
| `LLM_MAX_TOKENS_DISTILL` | 500 | Tokens máximos na síntese de chunk canônico |
| `DISTILL_CONTENT_LIMIT` | 3000 chars | Limite de conteúdo concatenado enviado ao LLM por cluster |
| `MAX_SUMMARY_SIZE` | 2000 chars | Tamanho máximo do sumário automático de `_raw/` |
| `KMEANS_MAX_K` | min(10, n-1) | Número máximo de clusters testados no elbow method |
| `HYBRID_ALPHA` | 0.7 | Peso da similaridade semântica na combinação híbrida (BM25 = 1 − α = 0.3) |
| `HYBRID_THRESHOLD_DEFAULT` | `None` | Threshold adaptativo padrão (sem filtro). Consumidores definem por contexto: brainstorm=0.0, generate-tasks=0.10, query=0.15 |
| `HYBRID_MINMAX_FLOOR` | 0.0 | Floor da normalização min-max: quando todos os scores são idênticos, retorna 0.0 para evitar divisão por zero |

### 5.3 Pesos do Utility Signal

| Peso | Métrica LATTE | Justificativa |
|---|---|---|
| **0.4** | `overwrite_rate` | Overwrites indicam conflitos de dependência — hints podem ter sugerido dependências erradas |
| **0.3** | `waste_ratio` | Chars desperdiçados indicam esforço mal direcionado — hints podem ter sido irrelevantes |
| **0.3** | `idle_ratio` | Workers ociosos indicam paralelismo mal planejado — hints podem ter sugerido decomposição inadequada |

### 5.4 Modelo de Decay

```python
from decay import apply_decay

# Após cada feature, aplicar decay a chunks inativos:
affected = apply_decay(
    inactivity_threshold=5,  # top-5 mais recentes são imunes
    decay_amount=0.01,       # perde 0.01 por ciclo de inatividade
    floor=0.1,               # nunca abaixo de 0.1
)
```

**Exemplo de evolução de scores:**
```
Feature 003: Chunk usado → score 0.5 + 0.08 = 0.58
Feature 004: Chunk NÃO usado → sem update
Feature 005: Chunk NÃO usado → sem update
Feature 006: Chunk NÃO usado → sem update
Feature 007: Chunk NÃO usado → sem update
Feature 008: Chunk NÃO usado → decay: 0.58 - 0.01 = 0.57
Feature 009: Chunk NÃO usado → decay: 0.57 - 0.01 = 0.56
... continua até floor 0.1
```

base_confidence: 0.5
lifecycle: draft

## 7. Constraints e Edge Cases

### 7.1 Constraints

1. **claude nativo:** Tudo roda localmente — embeddings via `all-MiniLM-L6-v2` (23MB, CPU), índice em SQLite. Sem APIs externas, sem GPU.
2. **Wiki como source of truth:** O índice SQLite é sempre reconstruível a partir da wiki. Nenhuma operação modifica arquivos `.md` originais.
3. **Chunking por seção:** Documentos quebrados em headings `##`, com metadados (source, heading_path, tags). Chunks > 4096 chars são subdivididos; < 50 chars são ignorados.
4. **Scores persistem:** Atrelados a `content_hash` (SHA256), sobrevivem a re-indexações. Novo conteúdo = novo hash = score resetado para 0.5.
5. **Distillation não destrutiva:** Nunca deleta conteúdo original da wiki. Chunks sintéticos marcados como `source=_distilled/`. Chunks originais têm score zerado, não removidos.
6. **Cold start resiliente:** Scores neutros (0.5), sistema funciona como retrieval sem feedback até acumular 3+ features.
7. **Modelo de embedding fixo:** Trocar modelo = re-indexação completa (aceitável, index < 30s).

### 7.2 Edge Cases

| # | Edge Case | Comportamento |
|---|---|---|
| 1 | **Wiki vazia** | Índice vazio, retrieval retorna lista vazia. G₀ gerado sem hints (fallback gracioso). |
| 2 | **Documento muito grande (> 1M tokens)** | Chunking em seções, limite de 4096 chars por chunk. Excedente truncado com warning. |
| 3 | **Re-indexação** | Scores preservados por `content_hash`. Chunks removidos da wiki têm scores arquivados (não perdidos). |
| 4 | **Modelo de embedding não instalado** | `pip install sentence-transformers` automático no primeiro uso. Se falhar, indexing aborta com mensagem clara. |
| 5 | **Colisão de hash** | Dois chunks idênticos em docs diferentes → tratados como entradas separadas (metadados diferentes), scores shared via `INSERT OR REPLACE`. |
| 6 | **Cold start (< 3 features)** | Scores neutros (0.5), todos os chunks têm peso igual. Sistema funciona como retrieval sem feedback. |
| 7 | **Distillation sem massa crítica (< 30 chunks)** | No-op com warning: "insufficient data for distillation". |
| 8 | **Chunk muito curto (< 50 chars)** | Ignorado na indexação (títulos soltos, linhas em branco). |
| 9 | **Encoding quebrado** | Documento com caracteres inválidos → chunk ignorado, warning logado, indexação continua. |

base_confidence: 0.5
lifecycle: draft

## 9. Dependências

### 9.1 Feature 001 (LATTE Coordination)

A Feature 002 **depende** da Feature 001 especificamente para o **M2.3 (Hint Scoring + Feedback Loop)**. O feedback loop consome métricas de coordenação geradas pelo `sdd-validate` pós-execução LATTE:

- `overwrite_rate` — tasks que tiveram output sobrescrito por outro worker
- `waste_ratio` — caracteres produzidos e descartados
- `idle_ratio` — % de rounds sem progresso

**Sem a Feature 001**, os milestones M2.1 (Indexação), M2.2 (Retrieval) e M2.4 (Distillation) funcionam independentemente. Apenas o feedback loop (M2.3) fica inoperante — scores permanecem neutros (0.5) e o sistema opera como retrieval semântico puro, ainda útil mas sem o ciclo de melhoria contínua.

### 9.2 Feature 003 (Hybrid Retrieval)

A Feature 003 **depende** da Feature 002 para o índice semântico (SQLite + embeddings) e para o pipeline de chunking. Ela **não depende** da Feature 001 (LATTE), pois o retrieval híbrido opera exclusivamente no plano de busca, sem consumir métricas de coordenação.

**Dependências externas adicionais da Feature 003:**
- `rank-bm25` (pip) — implementação BM25Okapi para scoring lexical

base_confidence: 0.5
lifecycle: draft

## 11. Tasks (Resumo do DAG)

### Feature 002 (Experiential Memory)
- **Total:** 30 tasks atômicas em 4 fases canônicas
- **Fase 1 — Fundação:** T001–T004 (indexação semântica)
- **Fase 2 — Implementação:** T005–T016 (retrieval + scoring + distillation)
- **Fase 3 — Validação:** T017–T024 (8 smoke tests, 53% paralelizáveis)
- **Fase 4 — Documentação:** T025–T030 (atualização de 6 páginas wiki)
- **Paralelismo:** 16/30 tasks (53%)
- **Ciclos:** 0
- **Dependências quebradas:** 0

DAG completo em: `specs/features/002-experiential-memory/tasks.md`

### Feature 003 (Hybrid Retrieval)
- **Total:** 14 tasks atômicas em 3 fases
- **Fase 1 — BM25 + Hybrid Search:** T001–T006 (bm25.py, search.py híbrido, cli_query.py --hybrid, normalize_frontmatter.py, integração wiki-query SKILL.md)
- **Fase 2 — Validação:** T007–T010 (test_hybrid_retrieval, smoke tests de qualidade híbrida vs semântica)
- **Fase 3 — Documentação:** T011–T014 (atualização de docs wiki, incluindo esta página)
- **Dependência:** Feature 002 (índice + chunker)

---
base_confidence: 0.5
lifecycle: draft

## 12. Relacionado

- **Spec 002:** `specs/features/002-experiential-memory/spec.md`
- **Plan 002 (ADRs):** `specs/features/002-experiential-memory/plan.md`
- **Tasks 002 (DAG):** `specs/features/002-experiential-memory/tasks.md`
- **Spec 003:** `specs/features/003-hybrid-retrieval/spec.md`
- **Plan 003:** `specs/features/003-hybrid-retrieval/plan.md`
- **Tasks 003:** `specs/features/003-hybrid-retrieval/tasks.md`
- **Paper A-MapReduce:** `wiki/_raw/A-MapReduce_ExecutingWideSearchviaAgenticMapReduce.md`
- **Paper LATTE:** `wiki/_raw/ImprovingtheEfficiencyofLanguageAgentTeamswithAdaptiveTaskGraphs.md`
- **Feature 001:** `specs/features/001-latte-coordination/spec.md` — dependência para feedback loop
- **Feature doc:** `wiki/projects/42_Framework/features/002-experiential-memory.md`
- **Dependência pip:** `rank-bm25` — BM25 lexical scoring para modo híbrido
- **Conceitos:** [[concepts/sdd|SDD]], [[concepts/obsidian-flow|Fluxo Obsidian]]
- **Toolkits:** brain toolkit — wiki-query, wiki-ingest, wiki-synthesize, wiki-dedup