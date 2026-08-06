```markdown
---
title: testifylint
---

# testifylint

## tenv

Duplicate feature in another linter. Replaced by usetesting.

```yaml
linters-settings:
  tenv:
    all: false
```


Checks usage of github.com/stretchr/testify.

```yaml
linters-settings:
  testifylint:
    enable-all: true
    disable:
      - blank-import
      - bool-compare
      - compares
      - contains
      - empty
      - encoded-compare
      - error-is-as
      - error-nil
      - expected-actual
      - float-compare
      - formatter
      - go-require
      - len
      - negative-positive
      - nil-compare
      - regexp
      - require-error
      - suite-broken-parallel
      - suite-dont-use-pkg
      - suite-extra-assert-call
      - suite-subtest-run
      - suite-thelper
      - useless-assert
    disable-all: true
    enable:
      - blank-import
      - bool-compare
      - compares
      - contains
      - empty
      - encoded-compare
      - error-is-as
      - error-nil
      - expected-actual
      - float-compare
      - formatter
      - go-require
      - len
      - negative-positive
      - nil-compare
      - regexp
      - require-error
      - suite-broken-parallel
      - suite-dont-use-pkg
      - suite-extra-assert-call
      - suite-subtest-run
      - suite-thelper
      - useless-assert
    bool-compare:
      ignore-custom-types: true
    expected-actual:
      pattern: ^expected$
    formatter:
      check-format-string: false
      require-f-funcs: true
    go-require:
      ignore-http-handlers: true
    require-error:
      fn-pattern: ^(Errorf?|NoErrorf?)$
    suite-extra-assert-call:
      mode: require
```


## bool-compare

To ignore user defined types (over builtin bool).

```yaml
bool-compare:
  ignore-custom-types: true
```

## expected-actual

Regexp for expected variable name.

```yaml
expected-actual:
  pattern: ^expected$
```

## formatter

To enable go vet's printf checks and require f-funcs if format string is used, even if there are no variable-length variables.

```yaml
formatter:
  check-format-string: false
  require-f-funcs: true
```

## go-require

To ignore HTTP handlers (like http.HandlerFunc).

```yaml
go-require:
  ignore-http-handlers: true
```

## require-error

Regexp for assertions to analyze. If defined, then only matched error assertions will be reported.

```yaml
require-error:
  fn-pattern: ^(Errorf?|NoErrorf?)$
```

## suite-extra-assert-call

To require or remove extra Assert() call?

```yaml
suite-extra-assert-call:
  mode: require
```
```