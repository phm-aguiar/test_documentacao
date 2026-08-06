```markdown
---
title: tagalign-linter.md

# tagliatelle

## tagalign

Check that struct tags are well aligned.

```yaml
linters-settings:
  tagalign:
    align: false
    sort: false
    order:
      - json
      - yaml
      - yml
      - toml
      - mapstructure
      - binding
      - validate
    strict: true
```

Checks the struct tags.

```yaml
linters-settings:
  tagliatelle:
    case:
      rules:
        json: camel
        yaml: camel
        xml: camel
        toml: camel
        bson: camel
        avro: snake
        mapstructure: kebab
        env: upperSnake
        envconfig: upperSnake
        whatever: snake
      extended-rules:
        json:
          case: camel
          extra-initialisms: true
          initialism-overrides:
            DB: true # add a new initialism
            LHS: false # disable a default initialism.
            # ...
      use-field-name: true
      ignored-fields:
        - Bar
        - Foo
      overrides:
        - pkg: foo/bar
          rules:
            json: snake
            xml: pascal
          extended-rules:
          use-field-name: true
          ignored-fields:
            - Bar
            - Foo
          ignore: true
```
```