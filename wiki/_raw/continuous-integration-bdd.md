---
resumo: "O texto explica como integrar Cucumber com diferentes sistemas de integração contínua, incluindo Rake, JUnit e Jenkins. Sugere o uso do formato JUnit para gerar relatórios que podem ser facilmente interpretados por esses sistemas."
---

## Rake

If your CI server is using [Rake](https://cucumber.io/docs/tools/ruby#rake), make sure that Rake executes your Cucumber task.

## JUnit output

Many CI servers can interpret XML files produced by the [Ant JUnit task](https://ant.apache.org/manual/Tasks/junit.html) and display them as HTML. Some can even create reports over time.

If you're using such a CI server, we recommend you use Cucumber with the `JUnit` formatter.

> To get started using Cucumber in [Jenkins](https://jenkins.io/), add a build step running `cucumber -f junit --out WORKSPACE` and then check the 'Publish JUnit test result report', and enter `\*.xml` in the 'Test report XMLs' field. Save and run. (Later improve by using a Rake task and placing your output in a subfolder).

If you're using [Ant](https://ant.apache.org/), you can run Cucumber with the [`exec`](https://ant.apache.org/manual/Tasks/exec.html) task.

## Jenkins

A Jenkins plugin is available that produces beautiful Cucumber reports.

Follow the install instructions for [Cucumber Reports plugin](https://github.com/jenkinsci/cucumber-reports-plugin).

Overview Page:

Report Page: