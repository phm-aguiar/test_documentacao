---
resumo: "O Spec-Driven Development é uma abordagem de engenharia de software focada em especificações executáveis que permitem orquestrar LLMs com contexto rígido e validação, promovendo um desenvolvimento mais eficiente e seguro."
---

# Spec-Driven Development — Série DSA Academy

> Série de 5 artigos da Equipe DSA (Data Science Academy) explorando o
> Spec-Driven Development como a nova arquitetura de engenharia de software
> na era dos Agentes de IA. Disponíveis apenas as Partes 1 e 2 nesta wiki.

## Estrutura da Série

- **Parte 1** — Sai o "Vibe Coding" Entra a Engenharia Guiada Por Intenção
- **Parte 2** — Anatomia de Uma Especificação Executável: EARS, GEARS e Markdown Estruturado
- **Parte 3** — O Ecossistema de Ferramentas: Spec Kit, Tessl, Claude Code e skills.md
- **Parte 4** — A Arquitetura Agêntica: Orquestrando LLMs com Contexto Rígido e Validação
- **Parte 5** — O Futuro do Desenvolvimento: A Redefinição do Papel do Engenheiro de Software

base_confidence: 0.5

## Parte 2 — Anatomia de Uma Especificação Executável

### Os Componentes Essenciais da Arquitetura SDD

| Artefato | Propósito |
|----------|-----------|
| **SPEC.md** | Define o "O Quê" e o "Porquê" — histórias de usuário, regras de negócio, critérios de aceitação |
| **PLAN.md** | A estratégia técnica — stack, schema, APIs, estrutura de diretórios |
| **TASKS.md** | Tarefas atômicas, sequenciais e verificáveis para execução por agentes |
| **constitution.md** | Leis imutáveis — guardrails éticos e técnicos permanentes |

### EARS e GEARS

Linguagens de especificação para reduzir ambiguidade no parsing por LLMs:

- **EARS** (Easy Approach to Requirements Syntax) — originalmente desenvolvida
  na Rolls-Royce para engenharia aeroespacial, redescoberta para SDD
- **GEARS** (Generalized Expression for AI-Ready Specs) — adaptação do EARS
  otimizada para tokenização e raciocínio lógico de modelos de IA modernos

Padrão unificado: `O <sujeito> deve <comportamento>`.

A precisão sintática funciona como uma "linguagem de programação para
requisitos", permitindo que agentes detectem conflitos lógicos antes de
escrever código.

### Markdown como Língua Franca da IA

- **Eficiência de tokens**: menos tokens que JSON/XML/YAML para mesma densidade
- **Hierarquia semântica**: cabeçalhos criam árvore hierárquica que modelos
  Transformer usam para ponderar importância
- **Natureza híbrida**: permite misturar linguagem natural com blocos de código,
  tabelas e diagramas (Mermaid.js)

### Arquivos de Contexto

- **`.cursorrules` / `CLAUDE.md` / `AGENTS.md`**: injetam instruções de sistema
  em cada prompt. No SDD avançado, o conteúdo é derivado dinamicamente da
  constitution.md e PLAN.md ativos
- **Memory Banks**: armazenam decisões arquiteturais passadas, lições aprendidas
  e preferências, simulando continuidade cognitiva sem reprocessar histórico

### Exemplo Prático

Pedido vago: "Crie uma app de lista de tarefas"

1. **Entrevista**: O agente questiona — multiusuário ou local? Precisa
   funcionar offline? Prioridade: velocidade ou consistência?
2. **Formalização EARS**:
   - "Quando o usuário adicionar uma nova tarefa, o sistema deve salvá-la
     imediatamente no banco local (SQLite) para latência zero"
   - "Enquanto houver conectividade, o sistema deve sincronizar alterações
     do banco local com a API remota"
3. **Validação e congelamento**: SPEC.md revisado e aprovado serve como input
   imutável para a fase de planejamento

---
base_confidence: 0.5

## Relacionado

- [[concepts/sdd|Spec-Driven Development (conceito)]]
- [[concepts/sdd-workflow|Fluxo de Trabalho SDD]]
- [[sdd-brainstorm]]|SDD Brainstorm]]
- sdd-generate-plan|SDD Generate Plan]]
- sdd-generate-tasks|SDD Generate Tasks]]