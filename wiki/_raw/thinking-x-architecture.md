---
resumo: "Este texto explora como as ferramentas de 'pensamento' como socratica, adversarial, pre-mortem, red team e bias inventory auxiliam na tomada de decisões de arquitetura, transformando-as em processos de validação científica. Isso aumenta a qualidade e robustez das soluções propostas."
---

# Thinking × Architecture

## The Connection

Decisões de arquitetura são exercícios de reasoning sob incerteza. Cada ADR
(ADR Template) é uma hipótese sobre o futuro do
sistema. As ferramentas de thinking — socrático, adversarial, pre-mortem —
são o método científico aplicado a essas hipóteses. ^[inferred]

Sem eles, ADRs viram justificativas retrospectivas. Com eles, cada ADR sobrevive
a um mini trial de fogo antes de ser commitado.

## Onde se Encontram

Cada ferramenta de thinking mapeia para uma fase da decisão arquitetural:

| Ferramenta | Fase da Decisão | Pergunta-chave |
|---|---|---|
| references/[[socratic-questioning|Socratic Questioning]] | Exploração do problema | "Quais premissas estamos assumindo?" |
| Dialectic Synthesis | Avaliação de alternativas | "Qual é o argumento mais forte contra nossa escolha?" |
| Pre-Mortem | Validação do design | "Daqui a 6 meses, por que isso falhou?" |
| references/[[red-team-adversarial|Red Team]] | Stress-test de segurança | "Como um adversário quebraria isso?" |
| Bias Inventory | Revisão do ADR | "Quais vieses estão distorcendo essa decisão?" |

## Cross-cutting Insight

Um ADR que passou por socratic questioning + pre-mortem + red team é
qualitativamente diferente de um ADR escrito direto. O primeiro carrega
evidência de que alternativas foram consideradas e riscos foram antecipados.
O segundo é uma anotação de intenção. ^[inferred]

**Padrão recomendado:** Para ADRs de alto impacto (mudança de banco, escolha
de arquitetura, decisão de make-vs-buy), execute o ciclo completo:

1. **Escreva o rascunho do ADR** (contexto, decisão, alternativas).
2. **Passe o references/[[socratic-questioning|Socratic Questioning]]** —
   documento as respostas como "Premissas validadas" no ADR.
3. **Execute um Pre-Mortem** —
   documente os riscos identificados como "Mitigações" no ADR.
4. **Se for security-critical, rode o references/[[red-team-adversarial|Red Team]]**.
5. **Revise o ADR final com o Bias Inventory**.

## Tensions and Trade-offs

- **Custo de tempo:** O ciclo completo pode levar horas. Reserve para decisões
  Type 1 (irreversíveis). Decisões Type 2 (reversíveis) podem pular o pre-mortem. ^[inferred]
- **Overthinking:** Aplicar todas as 5 ferramentas em toda decisão leva à
  paralisia analítica. Use o Mode Selection Guide
  para calibrar a profundidade.

## Open Questions

- Como medir o ROI de aplicar thinking tools em ADRs?
- Existe um formato de ADR "aumentado" que inclua campos para socratic/pre-mortem/red-team?
- Em times ágeis, quem executa o papel de red team quando não há pentester dedicado?

## Related

- ADR Template
- references/[[system-design|System Design Guide]]
- references/[[socratic-questioning|Socratic Questioning]]
- Pre-Mortem Analysis
- references/[[red-team-adversarial|Red Team Adversarial]]
- Dialectic Synthesis
- Cognitive Bias Inventory
- Mode Selection Guide