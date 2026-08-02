---
resumo: "Este documento descreve as dimensões necessárias para uma entrevista interativa sobre a skill `sdd-brainstorm`, incluindo regras de ordem, uso exclusivo de uma pergunta por chamada e transformação em múltipla escolha quando possível. As dimensões abordadas são o escopo da feature e cenários alternativos/edge cases."
---

# Dimensões da Entrevista Interativa

Este documento define as dimensões que a skill `sdd-brainstorm` deve cobrir durante
a entrevista com `AskUserQuestion`. Cada dimensão tem perguntas-base, dicas de follow-up
e critérios de "pronto" para saber quando avançar.

## Regras gerais

- **Ordem:** siga a ordem abaixo, mas seja flexível — se o usuário já respondeu
  uma dimensão antes de você perguntar, marque como coberta e pule.
- **Uma pergunta por `AskUserQuestion`:** nunca empilhe dimensões na mesma chamada.
- **Múltipla escolha sempre que possível:** transforme perguntas abertas em
  opções quando fizer sentido.
- **Critério de pronto:** cada dimensão lista o que constitui "insumo suficiente".

summary: "Knowledge page - summary pending"
base_confidence: 0.5
lifecycle: draft

## 2. Escopo (Scope)

**O que descobrir:** O que entra e o que explicitamente NÃO entra nessa feature.

**Perguntas-base:**
- "O que essa feature DEVE fazer? Liste os 2-3 comportamentos principais."
- "O que definitivamente NÃO faz parte dessa feature? (vamos deixar explícito)"

**Follow-ups se vago:**
- "Isso que você mencionou — é core ou nice-to-have?"
- "Se tivesse que cortar algo por prazo, o que sairia primeiro?"

**Pronto quando:** Tem lista de "dentro" com 2-5 itens e lista de "fora" com pelo
menos 1 item explícito.

summary: "Knowledge page - summary pending"
base_confidence: 0.5
lifecycle: draft

## 4. Cenários Alternativos e Edge Cases

**O que descobrir:** O que pode dar errado? Como o sistema reage?

**Perguntas-base:**
- "O que acontece se [input inválido / falha de rede / dado faltando]?"
- "Tem cenário de concorrência? (dois usuários ao mesmo tempo)"
- "O que acontece se o serviço externo X estiver fora do ar?"

**Follow-ups se vago:**
- "Já viu esse problema acontecer em feature parecida?"
- "Qual o pior caso possível aqui?"

**Pronto quando:** Pelo menos 2 edge cases identificados com comportamento esperado
definido para cada um.

summary: "Knowledge page - summary pending"
base_confidence: 0.5
lifecycle: draft

## 6. Critérios de Sucesso (Success Criteria)

**O que descobrir:** Como saber que a feature está pronta e funcionando?

**Perguntas-base:**
- "Como a gente sabe que essa feature ficou pronta? O que define 'done'?"
- "Tem métrica de sucesso? (ex: 'reduzir tempo de X em 50%', '0 erros no log')"

**Follow-ups se vago:**
- "Se fosse testar manualmente, o que verificaria?"
- "Tem algum benchmark ou baseline atual pra comparar?"

**Pronto quando:** Pelo menos 2 critérios mensuráveis (checklist style).
Se o usuário não souber, sugira critérios padrão: "testes passam",
"cenário principal funciona fim a fim".

summary: "Knowledge page - summary pending"
base_confidence: 0.5
lifecycle: draft

## Atalhos e Flexibilidade

- **"Não sei"**: o usuário não sabe responder. Ofereça sugestões baseadas em
  práticas comuns e peça para ele escolher ou refinar.
- **"Confio em você"**: preencha a dimensão com defaults razoáveis e apresente
  para validação no spec draft.
- **"Pula essa"**: pule a dimensão e registre "Não especificado" no spec.
  Só pule se o usuário insistir.
- **Usuário já cobriu a dimensão antes de você perguntar**: marque como coberta
  e avance. Não repita.