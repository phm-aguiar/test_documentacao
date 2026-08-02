---
resumo: "Guia sobre como definir variáveis de ambiente no Cucumber, focando na segurança e instruções específicas para diferentes sistemas operacionais."
---

## Terminal

If you are using a terminal to run Cucumber, you should define environment variables in the same terminal.

This also applies to terminals embedded in an editor such as Visual Studio Code or IntelliJ IDEA.

### Windows

```shell
setx /M CUCUMBER_PUBLISH_TOKEN "some-secret-token"
```

### Bash / Zsh

```shell
export CUCUMBER_PUBLISH_TOKEN=some-secret-token
```

## Editor / IDE

If you are using an editor or IDE to run Cucumber via a menu or shortcut, you should define environment variables in the editor.

If you are using a terminal embedded in the IDE, see the [Terminal](#terminal) section above.

### IntelliJ IDEA / WebStorm / RubyMine

Click the *Run/Debug Configuration* dropdown in the toolbar:

![Run/Debug Configuration](https://cucumber.io/assets/images/run-debug-configuration-2f61f825bf9a8d3b9b56c3699125dbd4.png)

Click on the *Environment Variables* field.

![Environment Variabled Field](https://cucumber.io/assets/images/environment-variables-field-269a504e7593a3a1e32abadead65017c.png)

Enter the environment variable and its value into the dialog.

![Run/Debug Configuration](https://cucumber.io/assets/images/enter-environment-variable-cbc7c27c19106fb89cb2a6ad39f09213.png)

### Other editors

Check the documentation for your editor, or help us improving this documentation by editing this page (link at the bottom of the page).

## Continuous Integration Servers

Every Continuous Integration server has a different mechanism for defining environment variables. Please consult the documentation for your CI server about how to do this.