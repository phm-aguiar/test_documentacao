---
resumo: "O Cucumber usa a especificação SemVer para numerar as versões, onde mudanças na parte mais à direita (patch) não exigem ação, alterações na meio (minor) também, enquanto uma mudança na mais à esquerda (major) pode quebrar funcionalidades existentes. Para obter detalhes sobre as mudanças e conselhos de atualização em versões maiores, consulte os registros de alterações específicos para cada implementação do Cucumber."
---

## Versioning

Cucumber follows the [SemVer](http://semver.org/) specification for release numbers. Essentially, this means that:

- If only the right-hand (patch) number in the release changes, you don't need to worry.
- If the middle number (minor) number in the release changes, you don't need to worry.
- If the left-hand (major) number changes, you can expect that things might break.

## Release

You can read the history file to learn about the changes in every release, and see advice on upgrading across major versions where applicable:

- Cucumber-JVM
- Cucumber-JVM-Scala
- Cucumber-JS
- Cucumber-Ruby
	- Changelog [https://github.com/cucumber/cucumber-ruby/blob/main/CHANGELOG.md](https://github.com/cucumber/cucumber-ruby/blob/main/CHANGELOG.md)