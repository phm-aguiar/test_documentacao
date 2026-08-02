---
resumo: "Gherkin Syntax Reference é uma linguagem de domínio específico (DSL) usada para descrever comportamentos e cenários de sistema em um formato legível, facilitando a comunicação entre equipes técnicas. Ela suporta vários idiomas e segue uma estrutura básica com keywords como 'Funcionalidade', 'Cenario', 'Dado', 'Quando' e 'Entao'."
---

# Gherkin Syntax Reference

## Palavras-chave

| Keyword | Proposito |
|---|---|
| `Funcionalidade:` | Nome da funcionalidade sendo testada |
| `Cenario:` | Um cenario de teste especifico |
| `Dado` | Pre-condicao / contexto |
| `Quando` | Acao do usuario/sistema |
| `Entao` | Resultado esperado |
| `E` | Conjuncao (adiciona mais steps) |
| `Mas` | Conjuncao negativa |
| `Background` | Steps comuns a todos os cenarios |
| `Esquema do Cenario:` | Cenario parametrizado com tabela |
| `Exemplos:` | Tabela de dados para Esquema do Cenario |

## Idioma
Use `# language: pt` para portugues. O Gherkin suporta 70+ idiomas.

## Estrutura minima
```gherkin
# language: pt
Funcionalidade: Nome
  Descricao opcional

  Cenario: Nome do cenario
    Dado contexto
    Quando acao
    Entao resultado
```