# _intro

## Table of Contents

To see a list of supported linters and which linters are enabled/disabled:

```bash
golangci-lint help linters
```

## Enabled by Default

<table>
  <thead>
    <tr>
      <th>Name</th>
      <th>Description</th>
      <th>Presets</th>
      <th>AutoFix</th>
      <th>Since</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[errcheck](#errcheck "errcheck configuration")</td>
      <td>Errcheck is a program for checking for unchecked errors in Go code. These unchecked errors can be critical bugs in some cases.</td>
      <td>bugs, error</td>
      <td></td>
      <td>v1.0.0</td>
    </tr>
    <tr>
      <td>[gosimple](#gosimple "gosimple configuration")</td>
      <td>Linter for Go source code that specializes in simplifying code.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.20.0</td>
    </tr>
    <tr>
      <td>[govet](#govet "govet configuration")</td>
      <td>Vet examines Go source code and reports suspicious constructs. It is roughly the same as 'go vet' and uses its passes.</td>
      <td>bugs, metalinter</td>
      <td>✔</td>
      <td>v1.0.0</td>
    </tr>
    <tr>
      <td>[ineffassign](#[[ineffassign]] "[[ineffassign]] has no configuration")</td>
      <td>Detects when assignments to existing variables are not used.</td>
      <td>unused</td>
      <td></td>
      <td>v1.0.0</td>
    </tr>
    <tr>
      <td>[staticcheck](#staticcheck "staticcheck configuration")</td>
      <td>It's a set of rules from staticcheck. It's not the same thing as the staticcheck binary. The author of staticcheck doesn't support or approve the use of staticcheck as a library inside golangci-lint.</td>
      <td>bugs, metalinter</td>
      <td>✔</td>
      <td>v1.0.0</td>
    </tr>
    <tr>
      <td>[unused](#unused "unused configuration")</td>
      <td>Checks Go code for unused constants, variables, functions and types.</td>
      <td>unused</td>
      <td></td>
      <td>v1.20.0</td>
    </tr>
  </tbody>
</table>

## Disabled by Default

<table>
  <thead>
    <tr>
      <th>Name</th>
      <th>Description</th>
      <th>Presets</th>
      <th>AutoFix</th>
      <th>Since</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[asasalint](#asasalint "asasalint configuration")</td>
      <td>Check for pass \[\]any as any in variadic func(...any).</td>
      <td>bugs</td>
      <td></td>
      <td>v1.47.0</td>
    </tr>
    <tr>
      <td>[asciicheck](#asciicheck "asciicheck has no configuration")</td>
      <td>Checks that all code identifiers does not have non-ASCII symbols in the name.</td>
      <td>bugs, style</td>
      <td></td>
      <td>v1.26.0</td>
    </tr>
    <tr>
      <td>[bidichk](#bidichk "bidichk configuration")</td>
      <td>Checks for dangerous unicode character sequences.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.43.0</td>
    </tr>
    <tr>
      <td>[bodyclose](#bodyclose "bodyclose has no configuration")</td>
      <td>Checks whether HTTP response body is closed successfully.</td>
      <td>performance, bugs</td>
      <td></td>
      <td>v1.18.0</td>
    </tr>
    <tr>
      <td>[canonicalheader](#canonicalheader "canonicalheader has no configuration")</td>
      <td>Canonicalheader checks whether net/http.Header uses canonical header.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.58.0</td>
    </tr>
    <tr>
      <td>[containedctx](#containedctx "containedctx has no configuration")</td>
      <td>Containedctx is a linter that detects struct contained context.Context field.</td>
      <td>style</td>
      <td></td>
      <td>v1.44.0</td>
    </tr>
    <tr>
      <td>[contextcheck](#contextcheck "contextcheck has no configuration")</td>
      <td>Check whether the function uses a non-inherited context.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.43.0</td>
    </tr>
    <tr>
      <td>[copyloopvar](#copyloopvar "copyloopvar configuration")</td>
      <td>A linter detects places where loop variables are copied.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.57.0</td>
    </tr>
    <tr>
      <td>[cyclop](#cyclop "cyclop configuration")</td>
      <td>Checks function and package cyclomatic complexity.</td>
      <td>complexity</td>
      <td></td>
      <td>v1.37.0</td>
    </tr>
    <tr>
      <td>[decorder](#decorder "decorder configuration")</td>
      <td>Check declaration order and count of types, constants, variables and functions.</td>
      <td>style</td>
      <td></td>
      <td>v1.44.0</td>
    </tr>
    <tr>
      <td>[depguard](#depguard "depguard configuration")</td>
      <td>Go linter that checks if package imports are in a list of acceptable packages.</td>
      <td>style, import, module</td>
      <td></td>
      <td>v1.4.0</td>
    </tr>
    <tr>
      <td>[dogsled](#dogsled "dogsled configuration")</td>
      <td>Checks assignments with too many blank identifiers (e.g. x, *,* , \_,:= f()).</td>
      <td>style</td>
      <td></td>
      <td>v1.19.0</td>
    </tr>
    <tr>
      <td>[dupl](#dupl "dupl configuration")</td>
      <td>Detects duplicate fragments of code.</td>
      <td>style</td>
      <td></td>
      <td>v1.0.0</td>
    </tr>
    <tr>
      <td>[dupword](#dupword "dupword configuration")</td>
      <td>Checks for duplicate words in the source code.</td>
      <td>comment</td>
      <td>✔</td>
      <td>v1.50.0</td>
    </tr>
    <tr>
      <td>[durationcheck](#durationcheck "durationcheck has no configuration")</td>
      <td>Check for two durations multiplied together.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.37.0</td>
    </tr>
    <tr>
      <td>[err113](#err113 "err113 has no configuration")</td>
      <td>Go linter to check the errors handling expressions.</td>
      <td>style, error</td>
      <td>✔</td>
      <td>v1.26.0</td>
    </tr>
    <tr>
      <td>[errchkjson](#errchkjson "errchkjson configuration")</td>
      <td>Checks types passed to the json encoding functions. Reports unsupported types and reports occurrences where the check for the returned error can be omitted.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.44.0</td>
    </tr>
    <tr>
      <td>[errname](#errname "errname has no configuration")</td>
      <td>Checks that sentinel errors are prefixed with the `Err` and error types are suffixed with the `Error`.</td>
      <td>style</td>
      <td></td>
      <td>v1.42.0</td>
    </tr>
    <tr>
      <td>[errorlint](#errorlint "errorlint configuration")</td>
      <td>Errorlint is a linter for which can be used to find code that will cause problems with the error wrapping scheme introduced in Go 1.13.</td>
      <td>bugs, error</td>
      <td>✔</td>
      <td>v1.32.0</td>
    </tr>
    <tr>
      <td>[exhaustive](#exhaustive "exhaustive configuration")</td>
      <td>Check exhaustiveness of enum switch statements.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.28.0</td>
    </tr>
    <tr>
      <td>[exhaustruct](#exhaustruct "exhaustruct configuration")</td>
      <td>Checks if all structure fields are initialized.</td>
      <td>style, test</td>
      <td></td>
      <td>v1.46.0</td>
    </tr>
    <tr>
      <td>[exptostd](#exptostd "exptostd has no configuration")</td>
      <td>Detects functions from golang.org/x/exp/ that can be replaced by std functions.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.63.0</td>
    </tr>
    <tr>
      <td>[fatcontext](#fatcontext "fatcontext configuration")</td>
      <td>Detects nested contexts in loops and function literals.</td>
      <td>performance</td>
      <td>✔</td>
      <td>v1.58.0</td>
    </tr>
    <tr>
      <td>[forbidigo](#forbidigo "forbidigo configuration")</td>
      <td>Forbids identifiers.</td>
      <td>style</td>
      <td></td>
      <td>v1.34.0</td>
    </tr>
    <tr>
      <td>[forcetypeassert](#forcetypeassert "forcetypeassert has no configuration")</td>
      <td>Finds forced type assertions.</td>
      <td>style</td>
      <td></td>
      <td>v1.38.0</td>
    </tr>
    <tr>
      <td>[funlen](#funlen "funlen configuration")</td>
      <td>Checks for long functions.</td>
      <td>complexity</td>
      <td></td>
      <td>v1.18.0</td>
    </tr>
    <tr>
      <td>[gci](#gci "gci configuration")</td>
      <td>Checks if code and import statements are formatted, with additional rules.</td>
      <td>format, import</td>
      <td>✔</td>
      <td>v1.30.0</td>
    </tr>
    <tr>
      <td>[ginkgolinter](#ginkgolinter "ginkgolinter configuration")</td>
      <td>Enforces standards of using ginkgo and gomega.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.51.0</td>
    </tr>
    <tr>
      <td>[gocheckcompilerdirectives](#gocheckcompilerdirectives "gocheckcompilerdirectives has no configuration")</td>
      <td>Checks that go compiler directive comments (//go:) are valid.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.51.0</td>
    </tr>
    <tr>
      <td>[gochecknoglobals](#gochecknoglobals "gochecknoglobals has no configuration")</td>
      <td>Check that no global variables exist.</td>
      <td>style</td>
      <td></td>
      <td>v1.12.0</td>
    </tr>
    <tr>
      <td>[gochecknoinits](#gochecknoinits "gochecknoinits has no configuration")</td>
      <td>Checks that no init functions are present in Go code.</td>
      <td>style</td>
      <td></td>
      <td>v1.12.0</td>
    </tr>
    <tr>
      <td>[gochecksumtype](#gochecksumtype "gochecksumtype configuration")</td>
      <td>Run exhaustiveness checks on Go "sum types".</td>
      <td>bugs</td>
      <td></td>
      <td>v1.55.0</td>
    </tr>
    <tr>
      <td>[gocognit](#gocognit "gocognit configuration")</td>
      <td>Computes and checks the cognitive complexity of functions.</td>
      <td>complexity</td>
      <td></td>
      <td>v1.20.0</td>
    </tr>
    <tr>
      <td>[goconst](#goconst "goconst configuration")</td>
      <td>Finds repeated strings that could be replaced by a constant.</td>
      <td>style</td>
      <td></td>
      <td>v1.0.0</td>
    </tr>
    <tr>
      <td>[gocritic](#[[gocritic]] "[[gocritic]] configuration")</td>
      <td>Provides diagnostics that check for bugs, performance and style issues.   Extensible without recompilation through dynamic rules.   Dynamic rules are written declaratively with AST patterns, filters, report message and optional suggestion.</td>
      <td>style, metalinter</td>
      <td>✔</td>
      <td>v1.12.0</td>
    </tr>
    <tr>
      <td>[gocyclo](#gocyclo "gocyclo configuration")</td>
      <td>Computes and checks the cyclomatic complexity of functions.</td>
      <td>complexity</td>
      <td></td>
      <td>v1.0.0</td>
    </tr>
    <tr>
      <td>[godot](#godot "godot configuration")</td>
      <td>Check if comments end in a period.</td>
      <td>style, comment</td>
      <td>✔</td>
      <td>v1.25.0</td>
    </tr>
    <tr>
      <td>[godox](#godox "godox configuration")</td>
      <td>Detects usage of FIXME, TODO and other keywords inside comments.</td>
      <td>style, comment</td>
      <td></td>
      <td>v1.19.0</td>
    </tr>
    <tr>
      <td>[gofmt](#gofmt "gofmt configuration")</td>
      <td>Checks if the code is formatted according to 'gofmt' command.</td>
      <td>format</td>
      <td>✔</td>
      <td>v1.0.0</td>
    </tr>
    <tr>
      <td>[gofumpt](#gofumpt "gofumpt configuration")</td>
      <td>Checks if code and import statements are formatted, with additional rules.</td>
      <td>format</td>
      <td>✔</td>
      <td>v1.28.0</td>
    </tr>
    <tr>
      <td>[goheader](#goheader "goheader configuration")</td>
      <td>Checks if file header matches to pattern.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.28.0</td>
    </tr>
    <tr>
      <td>[goimports](#goimports "goimports configuration")</td>
      <td>Checks if the code and import statements are formatted according to the 'goimports' command.</td>
      <td>format, import</td>
      <td>✔</td>
      <td>v1.20.0</td>
    </tr>
    <tr>
      <td>[gomoddirectives](#gomoddirectives "gomoddirectives configuration")</td>
      <td>Manage the use of 'replace', 'retract', and 'excludes' directives in go.mod.</td>
      <td>style, module</td>
      <td></td>
      <td>v1.39.0</td>
    </tr>
    <tr>
      <td>[gomodguard](#gomodguard "gomodguard configuration")</td>
      <td>Allow and block list linter for direct Go module dependencies. This is different from depguard where there are different block types for example version constraints and module recommendations.</td>
      <td>style, import, module</td>
      <td></td>
      <td>v1.25.0</td>
    </tr>
    <tr>
      <td>[goprintffuncname](#goprintffuncname "goprintffuncname has no configuration")</td>
      <td>Checks that printf-like functions are named with `f` at the end.</td>
      <td>style</td>
      <td></td>
      <td>v1.23.0</td>
    </tr>
    <tr>
      <td>[gosec](#gosec "gosec configuration")</td>
      <td>Inspects source code for security problems.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.0.0</td>
    </tr>
    <tr>
      <td>[gosmopolitan](#gosmopolitan "gosmopolitan configuration")</td>
      <td>Report certain i18n/l10n anti-patterns in your Go codebase.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.53.0</td>
    </tr>
    <tr>
      <td>[grouper](#grouper "grouper configuration")</td>
      <td>Analyze expression groups.</td>
      <td>style</td>
      <td></td>
      <td>v1.44.0</td>
    </tr>
    <tr>
      <td>[iface](#iface "iface configuration")</td>
      <td>Detect the incorrect use of interfaces, helping developers avoid interface pollution.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.62.0</td>
    </tr>
    <tr>
      <td>[importas](#importas "importas configuration")</td>
      <td>Enforces consistent import aliases.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.38.0</td>
    </tr>
    <tr>
      <td>[inamedparam](#inamedparam "inamedparam configuration")</td>
      <td>Reports interfaces with unnamed method parameters.</td>
      <td>style</td>
      <td></td>
      <td>v1.55.0</td>
    </tr>
    <tr>
      <td>[interfacebloat](#interfacebloat "interfacebloat configuration")</td>
      <td>A linter that checks the number of methods inside an interface.</td>
      <td>style</td>
      <td></td>
      <td>v1.49.0</td>
    </tr>
    <tr>
      <td>[intrange](#intrange "intrange has no configuration")</td>
      <td>Intrange is a linter to find places where for loops could make use of an integer range.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.57.0</td>
    </tr>
    <tr>
      <td>[ireturn](#ireturn "ireturn configuration")</td>
      <td>Accept Interfaces, Return Concrete Types.</td>
      <td>style</td>
      <td></td>
      <td>v1.43.0</td>
    </tr>
    <tr>
      <td>[lll](#lll "lll configuration")</td>
      <td>Reports long lines.</td>
      <td>style</td>
      <td></td>
      <td>v1.8.0</td>
    </tr>
    <tr>
      <td>[loggercheck](#loggercheck "loggercheck configuration")</td>
      <td>Checks key value pairs for common logger libraries (kitlog,klog,logr,zap).</td>
      <td>style, bugs</td>
      <td></td>
      <td>v1.49.0</td>
    </tr>
    <tr>
      <td></td>
      <td>Maintidx measures the maintainability index of each function.</td>
      <td>complexity</td>
      <td></td>
      <td>v1.44.0</td>
    </tr>
    <tr>
      <td>[makezero](#makezero "makezero configuration")</td>
      <td>Finds slice declarations with non-zero initial length.</td>
      <td>style, bugs</td>
      <td></td>
      <td>v1.34.0</td>
    </tr>
    <tr>
      <td>[mirror](#mirror "mirror has no configuration")</td>
      <td>Reports wrong mirror patterns of bytes/strings usage.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.53.0</td>
    </tr>
    <tr>
      <td>[misspell](#misspell "misspell configuration")</td>
      <td>Finds commonly misspelled English words.</td>
      <td>style, comment</td>
      <td>✔</td>
      <td>v1.8.0</td>
    </tr>
    <tr>
      <td>[mnd](#mnd "mnd configuration")</td>
      <td>An analyzer to detect magic numbers.</td>
      <td>style</td>
      <td></td>
      <td>v1.22.0</td>
    </tr>
    <tr>
      <td>[musttag](#musttag "musttag configuration")</td>
      <td>Enforce field tags in (un)marshaled structs.</td>
      <td>style, bugs</td>
      <td></td>
      <td>v1.51.0</td>
    </tr>
    <tr>
      <td>[nakedret](#nakedret "nakedret configuration")</td>
      <td>Checks that functions with naked returns are not longer than a maximum size (can be zero).</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.19.0</td>
    </tr>
    <tr>
      <td>[nestif](#nestif "nestif configuration")</td>
      <td>Reports deeply nested if statements.</td>
      <td>complexity</td>
      <td></td>
      <td>v1.25.0</td>
    </tr>
    <tr>
      <td>[nilerr](#nilerr "nilerr has no configuration")</td>
      <td>Finds the code that returns nil even if it checks that the error is not nil.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.38.0</td>
    </tr>
    <tr>
      <td>[nilnesserr](#nilnesserr "nilnesserr has no configuration")</td>
      <td>Reports constructs that checks for err!= nil, but returns a different nil value error.   Powered by nilness and nilerr.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.63.0</td>
    </tr>
    <tr>
      <td>[nilnil](#nilnil "nilnil configuration")</td>
      <td>Checks that there is no simultaneous return of `nil` error and an invalid value.</td>
      <td>style</td>
      <td></td>
      <td>v1.43.0</td>
    </tr>
    <tr>
      <td>[nlreturn](#nlreturn "nlreturn configuration")</td>
      <td>Nlreturn checks for a new line before return and branch statements to increase code clarity.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.30.0</td>
    </tr>
    <tr>
      <td>[noctx](#noctx "noctx has no configuration")</td>
      <td>Finds sending http request without context.Context.</td>
      <td>performance, bugs</td>
      <td></td>
      <td>v1.28.0</td>
    </tr>
    <tr>
      <td>[nolintlint](#nolintlint "nolintlint configuration")</td>
      <td>Reports ill-formed or insufficient nolint directives.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.26.0</td>
    </tr>
    <tr>
      <td>[nonamedreturns](#nonamedreturns "nonamedreturns configuration")</td>
      <td>Reports all named returns.</td>
      <td>style</td>
      <td></td>
      <td>v1.46.0</td>
    </tr>
    <tr>
      <td>[nosprintfhostport](#nosprintfhostport "nosprintfhostport has no configuration")</td>
      <td>Checks for misuse of Sprintf to construct a host with port in a URL.</td>
      <td>style</td>
      <td></td>
      <td>v1.46.0</td>
    </tr>
    <tr>
      <td>[paralleltest](#paralleltest "paralleltest configuration")</td>
      <td>Detects missing usage of t.Parallel() method in your Go test.</td>
      <td>style, test</td>
      <td></td>
      <td>v1.33.0</td>
    </tr>
    <tr>
      <td>[perfsprint](#perfsprint "perfsprint configuration")</td>
      <td>Checks that fmt.Sprintf can be replaced with a faster alternative.</td>
      <td>performance</td>
      <td>✔</td>
      <td>v1.55.0</td>
    </tr>
    <tr>
      <td>[prealloc](#prealloc "prealloc configuration")</td>
      <td>Finds slice declarations that could potentially be pre-allocated.</td>
      <td>performance</td>
      <td></td>
      <td>v1.19.0</td>
    </tr>
    <tr>
      <td>[predeclared](#predeclared "predeclared configuration")</td>
      <td>Find code that shadows one of Go's predeclared identifiers.</td>
      <td>style</td>
      <td></td>
      <td>v1.35.0</td>
    </tr>
    <tr>
      <td>[promlinter](#promlinter "promlinter configuration")</td>
      <td>Check Prometheus metrics naming via promlint.</td>
      <td>style</td>
      <td></td>
      <td>v1.40.0</td>
    </tr>
    <tr>
      <td>[protogetter](#protogetter "protogetter configuration")</td>
      <td>Reports direct reads from proto message fields when getters should be used.</td>
      <td>bugs</td>
      <td>✔</td>
      <td>v1.55.0</td>
    </tr>
    <tr>
      <td>[reassign](#reassign "reassign configuration")</td>
      <td>Checks that package variables are not reassigned.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.49.0</td>
    </tr>
    <tr>
      <td>[recvcheck](#recvcheck "recvcheck configuration")</td>
      <td>Checks for receiver type consistency.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.62.0</td>
    </tr>
    <tr>
      <td>[revive](#revive "revive configuration")</td>
      <td>Fast, configurable, extensible, flexible, and beautiful linter for Go. Drop-in replacement of golint.</td>
      <td>style, metalinter</td>
      <td>✔</td>
      <td>v1.37.0</td>
    </tr>
    <tr>
      <td>[rowserrcheck](#rowserrcheck "rowserrcheck configuration")</td>
      <td>Checks whether Rows.Err of rows is checked successfully.</td>
      <td>bugs, sql</td>
      <td></td>
      <td>v1.23.0</td>
    </tr>
    <tr>
      <td>[sloglint](#sloglint "sloglint configuration")</td>
      <td>Ensure consistent code style when using log/slog.</td>
      <td>style</td>
      <td></td>
      <td>v1.55.0</td>
    </tr>
    <tr>
      <td>[spancheck](#spancheck "spancheck configuration")</td>
      <td>Checks for mistakes with OpenTelemetry/Census spans.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.56.0</td>
    </tr>
    <tr>
      <td>[sqlclosecheck](#sqlclosecheck "sqlclosecheck has no configuration")</td>
      <td>Checks that sql.Rows, sql.Stmt, sqlx.NamedStmt, pgx.Query are closed.</td>
      <td>bugs, sql</td>
      <td></td>
      <td>v1.28.0</td>
    </tr>
    <tr>
      <td>[stylecheck](#stylecheck "stylecheck configuration")</td>
      <td>Stylecheck is a replacement for golint.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.20.0</td>
    </tr>
    <tr>
      <td>[tagalign](#tagalign "tagalign configuration")</td>
      <td>Check that struct tags are well aligned.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.53.0</td>
    </tr>
    <tr>
      <td>[tagliatelle](#tagliatelle "tagliatelle configuration")</td>
      <td>Checks the struct tags.</td>
      <td>style</td>
      <td></td>
      <td>v1.40.0</td>
    </tr>
    <tr>
      <td>[testableexamples](#testableexamples "testableexamples has no configuration")</td>
      <td>Linter checks if examples are testable (have an expected output).</td>
      <td>test</td>
      <td></td>
      <td>v1.50.0</td>
    </tr>
    <tr>
      <td>[testifylint](#testifylint "testifylint configuration")</td>
      <td>Checks usage of github.com/stretchr/testify.</td>
      <td>test, bugs</td>
      <td>✔</td>
      <td>v1.55.0</td>
    </tr>
    <tr>
      <td>[testpackage](#testpackage "testpackage configuration")</td>
      <td>Linter that makes you use a separate \_test package.</td>
      <td>style, test</td>
      <td></td>
      <td>v1.25.0</td>
    </tr>
    <tr>
      <td>[thelper](#thelper "thelper configuration")</td>
      <td>Thelper detects tests helpers which is not start with t.Helper() method.</td>
      <td>test</td>
      <td></td>
      <td>v1.34.0</td>
    </tr>
    <tr>
      <td>[tparallel](#tparallel "tparallel has no configuration")</td>
      <td>Tparallel detects inappropriate usage of t.Parallel() method in your Go test codes.</td>
      <td>style, test</td>
      <td></td>
      <td>v1.32.0</td>
    </tr>
    <tr>
      <td>[unconvert](#unconvert "unconvert configuration")</td>
      <td>Remove unnecessary type conversions.</td>
      <td>style</td>
      <td></td>
      <td>v1.0.0</td>
    </tr>
    <tr>
      <td>[unparam](#unparam "unparam configuration")</td>
      <td>Reports unused function parameters.</td>
      <td>unused</td>
      <td></td>
      <td>v1.9.0</td>
    </tr>
    <tr>
      <td>[usestdlibvars](#usestdlibvars "usestdlibvars configuration")</td>
      <td>A linter that detect the possibility to use variables/constants from the Go standard library.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.48.0</td>
    </tr>
    <tr>
      <td>[usetesting](#usetesting "usetesting configuration")</td>
      <td>Reports uses of functions with replacement inside the testing package.</td>
      <td>test</td>
      <td>✔</td>
      <td>v1.63.0</td>
    </tr>
    <tr>
      <td>[varnamelen](#varnamelen "varnamelen configuration")</td>
      <td>Checks that the length of a variable's name matches its scope.</td>
      <td>style</td>
      <td></td>
      <td>v1.43.0</td>
    </tr>
    <tr>
      <td>[wastedassign](#wastedassign "wastedassign has no configuration")</td>
      <td>Finds wasted assignment statements.</td>
      <td>style</td>
      <td></td>
      <td>v1.38.0</td>
    </tr>
    <tr>
      <td>[whitespace](#whitespace "whitespace configuration")</td>
      <td>Whitespace is a linter that checks for unnecessary newlines at the start and end of functions, if, for, etc.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.19.0</td>
    </tr>
    <tr>
      <td>[wrapcheck](#wrapcheck "wrapcheck configuration")</td>
      <td>Checks that errors returned from external packages are wrapped.</td>
      <td>style, error</td>
      <td></td>
      <td>v1.32.0</td>
    </tr>
    <tr>
      <td>[wsl](#wsl "wsl configuration")</td>
      <td>Add or remove empty lines.</td>
      <td>style</td>
      <td>✔</td>
      <td>v1.20.0</td>
    </tr>
    <tr>
      <td>[zerologlint](#zerologlint "zerologlint has no configuration")</td>
      <td>Detects the wrong usage of `zerolog` that a user forgets to dispatch with `Send` or `Msg`.</td>
      <td>bugs</td>
      <td></td>
      <td>v1.53.0</td>
    </tr>
    <tr>
      <td>[tenv](#tenv "tenv has no configuration") ⚠</td>
      <td>Duplicate feature in another linter. Replaced by usetesting.</td>
      <td>test</td>
      <td></td>
      <td>v1.43.0</td>
    </tr>
  </tbody>
</table>

## Linters Configuration