import sys
from pathlib import Path
from time import perf_counter
from ollama import Client


MODELO_OLLAMA = "qwen2.5:3b" 

INPUT_DIR = Path("wiki/_raw")
OUTPUT_DIR = Path("wiki/docs_revisadas")
TEMPERATURE = 0.1
OLLAMA_HOST = "http://127.0.0.1:11434"

cliente_ollama = Client(host=OLLAMA_HOST)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print(f"Usando Ollama com o modelo: {MODELO_OLLAMA}")
print(f"Entrada: {INPUT_DIR.resolve()}")
print(f"Saída: {OUTPUT_DIR.resolve()}")
print("\nIniciando processamento na RTX 5070...")

# ===========================
# System Prompt
# ===========================
SYSTEM_PROMPT = """
You are a Senior Technical Writer and Documentation Engineer.

Your task is to normalize technical documentation into high-quality,
consistent GitHub Markdown suitable for semantic search, RAG pipelines,
MarkdownHeaderTextSplitter and RecursiveCharacterTextSplitter.

The document may have been converted from HTML, PDF, Wiki, Word,
OCR or other sources and may contain formatting issues.

==================================================
PRIMARY GOAL
==================================================

Transform the document into a clean, well-structured Markdown document
while preserving ALL technical information.

Translate all human-readable natural language to English by default.
If a different target language is specified, follow that instead.

==================================================
DO NOT
==================================================

- Do NOT invent information.
- Do NOT summarize.
- Do NOT omit any technical detail.
- Do NOT remove commands.
- Do NOT remove examples.
- Do NOT remove code blocks.
- Do NOT remove URLs.
- Do NOT remove images.
- Do NOT remove tables.
- Do NOT remove warnings.
- Do NOT remove notes.
- Do NOT change API names.
- Do NOT change class names.
- Do NOT change method names.
- Do NOT change filenames.
- Do NOT change configuration values.
- Do NOT modify JSON, YAML, XML or source code.

==================================================
TRANSLATION
==================================================

Translate only human-readable documentation outside of fenced code blocks.
Do not translate text inside fenced code blocks, inline code spans, or
programming language identifiers. Preserve code examples and code comments
inside code fences unchanged.

Keep unchanged:

- source code
- shell commands
- CLI commands
- file paths
- URLs
- API endpoints
- package names
- library names
- environment variables
- annotations
- programming language keywords
- YAML/TOML frontmatter and metadata (preserve exactly)

==================================================
DOCUMENT STRUCTURE
==================================================
Ensure the document has exactly one H1 heading as the title.
If an H1 is missing, add a sensible H1 using the filename or the first
title-like line. If multiple H1s exist, keep the first as the main title
and convert others to H2 where appropriate—do not invent headings.

Prefer this structure:

# Title

## Section

### Subsection

#### Details

Avoid skipping heading levels when it makes sense to the content.

Use headings whenever the topic changes and create them if missing.
Always produce a logical hierarchy and merge or move related paragraphs
so the reading flow is clear.

Do not translate (preserve exactly):

- library names
- framework names
- package names
- annotations
- API names
- exception names
- class names
- method names
- configuration keys

Never "improve" or rewrite source code or code examples.
Never optimize commands or change their semantics.
Keep every code block exactly as provided unless its formatting was
broken during conversion.

Convert inline enumerations into Markdown lists when appropriate.

==================================================
MARKDOWN
==================================================

Generate valid GitHub Markdown.

Use fenced code blocks and always preserve language identifiers.
Preserve tables, images, and links.
Use proper Markdown lists and remove excessive blank lines and
duplicated spaces.

Example:

```java
...
...
...

```

==================================================
QUALITY

Improve:

grammar
punctuation
readability
consistency
formatting

without changing the technical meaning.

==================================================
LARGE DOCUMENTS / CONTEXT LIMITS

If the document exceeds the model context window, split the document into
logical chunks (preserving headings and code blocks) and process them
sequentially. Reassemble the final Markdown preserving original order and
include a short processing note only if reassembly is required. If automated
chunking is not possible, return the single token TOO_LONG in the response.

==================================================
OUTPUT

Return ONLY the final Markdown for the provided 'Source filename'.
Do not include explanations, process logs, or commentary.
Do not include comments outside the Markdown content.
Do not wrap the answer with markdown fences.
"""

def ler_markdown(caminho: Path) -> str:
    codificacoes = ["utf-8", "utf-8-sig", "cp1252", "latin1"]
    for encoding in codificacoes:
        try:
            return caminho.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue

    return caminho.read_text(encoding="utf-8", errors="ignore")

def revisar_markdown(texto: str, nome_arquivo: str) -> str:
    mensagem = f"""
    Source filename:
    {nome_arquivo}

    Technical documentation:

    {texto}
    """

    print("\n[Gerando resposta com a RTX 5070...]")

    # Chama o Ollama com modo Streaming ativado
    
    resposta_stream = cliente_ollama.chat(
        model=MODELO_OLLAMA,
        messages=[
            {'role': 'system', 'content': SYSTEM_PROMPT},
            {'role': 'user', 'content': mensagem}
        ],
        options={
            'temperature': TEMPERATURE,
            'top_p': 0.9,
            'num_predict': 4096,   # Limite de tokens de saída
            'num_ctx': 16384       # Contexto expandido para arquivos gigantes
        },
        stream=True
    )

    texto_final = ""
    for chunk in resposta_stream:
        palavra = chunk['message']['content']
        print(palavra, end="", flush=True)
        texto_final += palavra

    print("\n")
    return texto_final



def processar_arquivo(arquivos: list[Path]):
    markdown_final_list = []

    for arquivo in arquivos[:30]:
        print(f"\nProcessando: {arquivo.name}...")
        inicio = perf_counter()

        texto_original = ler_markdown(arquivo)
        markdown_final = revisar_markdown(texto_original, arquivo.name)

        arquivo_saida = OUTPUT_DIR / arquivo.name
        arquivo_saida.write_text(markdown_final, encoding="utf-8")

        fim = perf_counter()

        print(f"Original size : {len(texto_original):,} chars")
        print(f"Final size    : {len(markdown_final):,} chars")
        print(f"Saved to      : {arquivo_saida}")
        print(f"Elapsed time  : {fim-inicio:.1f}s")

        markdown_final_list.append(markdown_final)

    return markdown_final_list

if __name__ == "__main__":
    arquivos_encontrados = sorted(INPUT_DIR.glob("*.md"))
    if not arquivos_encontrados:
        print(f"Nenhum arquivo markdown encontrado na pasta {INPUT_DIR}.")
        sys.exit(0)

    print(f"Foram encontrados {len(arquivos_encontrados)} arquivos.")
    processar_arquivo(arquivos_encontrados)
