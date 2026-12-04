Abaixo está um documento de Padrões e Governança pronto para servir de base (tipo um CONTRIBUTING.md ou ARCHITECTURE.md) para o seu repositório. Ele resolve a dúvida do Gherkin, trava a stack e define o template exato que cada time/aplicação deve seguir.
1. Regra de Ouro: Gherkin vs. Pytest Puro
Não force Gherkin em 100% do repositório. Gherkin existe para comunicação com o time de negócios; usá-lo para testar infraestrutura pura gera burocracia sem valor.
| Tipo de Teste | Formato Obrigatório | Quem lê | Regra de Linguagem |
|---|---|---|---|
| Jornada E2E e Fluxos de Aplicação (Front, API, Workers com regra de negócio) | Gherkin (pytest-bdd) | QA, Devs, PO/Negócios | 100% linguagem de negócio. Proibido citar infraestrutura ou tecnologia. |
| Infraestrutura Pura (RDS criado, criptografia S3, IAM, Security Group, conectividade, Glue job rodando) | Pytest puro (.py sem .feature) | QA, DevOps, Devs | Linguagem técnica direta, focado em asserts de estado real na AWS. |
Regras de escrita dos cenários Gherkin (.feature)
 * Idioma: Sempre iniciar o arquivo com # language: pt.
 * Termos proibidos no Gherkin: MFE, Angular, API Gateway, ALB, ECS, Lambda, SQS, DLQ, Kafka, Aurora, PostgreSQL, HTTP 200/201, JSON, endpoint, tabela.
 * Foco no "O quê", nunca no "Como": Toda a complexidade técnica (clicar no botão, capturar ID na resposta, consultar 15 tabelas, consumir Kafka) fica encapsulada nos arquivos steps/.
| Errado (Técnico demais) | Certo (Linguagem de Negócio) |
|---|---|
| Quando envio um POST no API Gateway da app_pedidos | Quando registro um novo pedido com dados válidos |
| E a Lambda produtora publica o JSON no tópico Kafka | E a notificação do pedido deve ser disponibilizada para os sistemas integrados |
| Então o registro aparece nas tabelas do Aurora Postgres | Então o pedido deve constar como confirmado na base de dados |
| Quando clico no botão btn-submit do MFE Angular | Quando finalizo a compra na tela de checkout |
2. Stack e Versões Padrão
Trave as versões no pyproject.toml e use a imagem Docker oficial do Playwright no CodeBuild para garantir que o ambiente local e a pipeline sejam idênticos.
 * Linguagem: Python 3.12 (estável, excelente suporte em imagens Docker e libs AWS).
 * Imagem Docker (CodeBuild): [mcr.microsoft.com/playwright/python:v1.49.0-noble](https://mcr.microsoft.com/playwright/python:v1.49.0-noble) (fixe sempre a tag exata).
 * Gerenciador de dependências: uv (muito mais rápido no CodeBuild) ou poetry, sempre com pyproject.toml + lockfile commitado.
Bibliotecas Padrão (Core)
| Categoria | Biblioteca | Função no Repositório |
|---|---|---|
| Core & BDD | pytest, pytest-bdd | Runner principal e execução de arquivos .feature |
| Relatórios | pytest-json-report | Relatório JSON detalhado (JUnit XML e Cucumber JSON já são nativos) |
| Paralelismo | pytest-xdist | Rodar cenários independentes em paralelo (-n auto) |
| Frontend E2E | playwright, pytest-playwright | Automação de MFE Angular (sempre headless na pipeline) |
| APIs | httpx | Chamadas HTTP reais (API Gateway / ALB) |
| AWS | boto3 | Interação real com SQS, SNS, S3, Glue, DynamoDB, SSM, Secrets Manager |
| Banco de Dados | psycopg[binary] | Conexão real com Aurora PostgreSQL |
| Mensageria | confluent-kafka | Consumidor/produtor real para validar eventos no Kafka |
| Assincronismo | tenacity | Retry e polling inteligente (substitui time.sleep()) |
| Massa & Config | faker, pydantic-settings | Geração de massa sintética e leitura tipada de variáveis de ambiente |
3. Estrutura Padrão do Repositório
qa-aws-postdeploy/
├── pyproject.toml                  # Dependências, markers obrigatórios e configs do Pytest
├── conftest.py                     # Fixtures globais (sessão AWS, env, teardown de massa)
├── buildspec.yml                   # Pipeline parametrizada do AWS CodeBuild
├── STANDARDS.md                    # Este documento de regras do repositório
│
├── shared/                         # Camada técnica reutilizável (zero regra de negócio específica)
│   ├── config.py                   # Leitura de ENV (dev/hml/stg) e busca dinâmica no SSM/Secrets Manager
│   ├── aws/                        # Clients reais: sqs.py, s3.py, glue.py, dynamodb.py, cloudwatch.py
│   ├── db/                         # Pool/conexão real com Aurora PostgreSQL
│   ├── kafka/                      # Consumer temporário de QA com filtro por correlation_id
│   ├── factories/                  # Geradores de massa base com prefixo rastreável
│   └── utils/                      # Helpers de polling (tenacity) e logs de diagnóstico
│
├── infra/                          # Testes puramente técnicos de infraestrutura (Pytest puro, SEM Gherkin)
│   ├── test_rds_aurora.py
│   ├── test_sqs_dlq_policies.py
│   └── test_glue_jobs.py
│
├── apps/                           # 1 pasta por aplicação que sofre deploy
│   ├── _template_app/              # Pasta modelo (copiar ao cadastrar uma nova aplicação)
│   ├── app_pedidos/
│   └── app_faturamento/
│
└── e2e/                            # Jornadas completas que cruzam 2 ou mais aplicações + MFE
    ├── features/                   # .feature em linguagem de negócio
    ├── steps/                      # Orquestração Front + API + Banco + Kafka
    └── pages/                      # Page Objects dos MFEs Angular (Playwright)

Template Padrão de cada Aplicação (apps/_template_app/)
Toda nova aplicação adicionada ao repositório deve copiar exatamente esta estrutura:
apps/app_exemplo/
├── conftest.py                     # Fixtures da app (URLs de fila, schemas, teardown específico)
├── features/                       # Cenários Gherkin (regras de negócio da app)
│   └── <funcionalidade>.feature
├── steps/                          # Implementação dos passos (sempre prefixo test_)
│   └── test_<funcionalidade>.py
├── pages/                          # (Opcional) Apenas se a aplicação tiver MFE próprio
│   └── <tela>_page.py
└── tests_infra/                    # (Opcional) Validações técnicas específicas da app (Pytest puro)
    └── test_infra_<app>.py

4. Regras de Execução, Tags e Dados
Para manter a suíte confiável rodando contra a infraestrutura real pós-deploy:
 * Taxonomia obrigatória de Tags (Markers):
   Todo cenário Gherkin ou teste Pytest deve ter pelo menos uma tag de escopo e uma de momento de execução:
   * Escopo: @app_<nome> ou @e2e ou @infra
   * Execução: @pos_deploy (rápido, crítico, roda logo após o deploy) e/ou @regressao (suíte completa).
 * Proibido time.sleep():
   Qualquer espera por processamento assíncrono (SQS -> Worker -> Aurora -> Kafka) deve usar tenacity com intervalo curto (ex.: 2s) e timeout definido (ex.: 30s).
 * Rastreabilidade e Teardown Obrigatório:
   * Toda massa gerada deve carregar o prefixo qa_auto_<uuid> em algum campo rastreável (nome, e-mail, external_id ou header).
   * Toda criação de dado real deve registrar o ID em uma fixture de limpeza (yield) para remover ou anular o registro ao final do teste — mesmo em caso de falha.
 * Zero Mocks e Zero Credenciais Hardcoded:
   * Nunca usar moto, unittest.mock ou page.route() para simular respostas.
   * Nunca commitar senhas, tokens ou URLs fixas. Tudo vem da IAM Role do CodeBuild + AWS SSM / Secrets Manager.
