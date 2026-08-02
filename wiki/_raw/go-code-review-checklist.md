---
resumo: "O guia de revisão de código Go fornece uma lista de verificações estruturadas para garantir que o código esteja de acordo com as boas práticas e padrões da linguagem, incluindo formatação, comentários e convenções de nomenclatura."
---

# Go Code Review Checklist

## Review Procedure

> Use `assets/review-template.md` when formatting the output of a code review to ensure consistent structure with Must Fix / Should Fix / Nits severity grouping.

1. Run `gofmt -d .` and `go vet ./...` to catch mechanical issues first
2. Read the diff file-by-file; for each file, check the categories below in order
3. Flag issues with specific line references and the rule name
4. After reviewing all files, re-read flagged items to verify they're genuine issues
5. Summarize findings grouped by severity (must-fix, should-fix, nit)

> **Validation**: After completing the review, re-read the diff once more to verify every flagged issue is real. Remove any finding you cannot justify with a specific line reference.

## Documentation

- [ ] **Comment sentences**: Comments are full sentences starting with the name being described, ending with a period → [[go-documentation]]
- [ ] **Doc comments**: All exported names have doc comments; non-trivial unexported declarations too → [[go-documentation]]
- [ ] **Package comments**: Package comment appears adjacent to package clause with no blank line → [[go-documentation]]
- [ ] **Named result parameters**: Only used when they clarify meaning (e.g., multiple same-type returns), not just to enable naked returns → [[go-documentation]]

## Naming

- [ ] **MixedCaps**: Use `MixedCaps` or `mixedCaps`, never underscores; unexported is `maxLength` not `MAX_LENGTH` → [[go-naming]]
- [ ] **Initialisms**: Keep consistent case: `URL`/`url`, `ID`/`id`, `HTTP`/`http` (e.g., `ServeHTTP`, `xmlHTTPRequest`) → [[go-naming]]
- [ ] **Variable names**: Short names for limited scope (`i`, `r`, `c`); longer names for wider scope → [[go-naming]]
- [ ] **Receiver names**: One or two letter abbreviation of type (`c` for `Client`); no `this`, `self`, `me`; consistent across methods → [[go-naming]]
- [ ] **Package names**: No stuttering (use `chubby.File` not `chubby.ChubbyFile`); avoid `util`, `common`, `misc` → [[go-packages]]
- [ ] **Avoid built-in names**: Don't shadow `error`, `string`, `len`, `cap`, `append`, `copy`, `new`, `make` → [[go-declarations]]

## Interfaces

- [ ] **Interface location**: Define in consumer package, not implementor; return concrete types from producers → [[go-interfaces]]
- [ ] **No premature interfaces**: Don't define before used; don't define "for mocking" on implementor side → [[go-interfaces]]
- [ ] **Receiver type**: Use pointer if mutating, has sync fields, or is large; value for small immutable types; don't mix → [[go-interfaces]]

## Security

- [ ] **Crypto rand**: Use `crypto/rand` for keys, not `math/rand` → [[go-defensive]]
- [ ] **Don't panic**: Use error returns for normal error handling; panic only for truly exceptional cases → [[go-defensive]]

## Functions

- [ ] **File ordering**: Types → constructors → exported methods → unexported → utilities → [[go-functions]]
- [ ] **Signature formatting**: All args on own lines with trailing comma when wrapping → [[go-functions]]
- [ ] **Naked parameters**: Add `/* name */` comments for ambiguous bool/int args, or use custom types → [[go-functions]]
- [ ] **Printf naming**: Functions accepting format strings end in `f` for `go vet` → [[go-functions]]

## Logging

- [ ] **Use slog**: New code uses `log/slog`, not `log` or `fmt.Println` for operational logging → [[go-logging]]
- [ ] **Structured fields**: Log messages use static strings with key-value attributes, not fmt.Sprintf → [[go-logging]]
- [ ] **Appropriate levels**: Debug for developer tracing, Info for notable events, Warn for recoverable issues, Error for failures → [[go-logging]]
- [ ] **No secrets in logs**: PII, credentials, and tokens are never logged → [[go-logging]]

## Generics

- [ ] **When to use**: Only when multiple types share identical logic and interfaces don't suffice → [[go-generics]]
- [ ] **Type aliases**: Use definitions for new types; aliases only for package migration → [[go-generics]]

## Automated Checks

Run automated pre-review checks:

```bash
bash scripts/pre-review.sh ./...         # text output
bash scripts/pre-review.sh --json ./...  # structured JSON output
```

Or manually: `gofmt -l <path> && go vet ./... && golangci-lint run ./...`

Fix any issues before proceeding to the checklist above. For linter setup and configuration, see [[go-linting]].

## Related Skills

- **Style foundations**: See [[go-style-core]] when resolving formatting debates or applying the clarity > simplicity > concision priority
- **Linting setup**: See [[go-linting]] when configuring golangci-lint or adding automated checks to CI
- **Error strategy**: See [[go-error-handling]] when reviewing error wrapping, sentinel errors, or the handle-once pattern
- **Naming conventions**: See [[go-naming]] when evaluating identifier names, receiver names, or package-symbol stuttering
- **Testing patterns**: See [[go-testing]] when reviewing test code for table-driven structure, failure messages, or helper usage
- **Concurrency safety**: See [[go-concurrency]] when reviewing goroutine lifetimes, channel usage, or mutex placement
- **Logging practices**: See [[go-logging]] when reviewing log usage, structured logging, or slog configuration

## Ver Também

- [[go-style-guide|Go Style Guide]] — Catálogo completo de tópicos Go
- [[synthesis/thinking-go|Thinking × Go]] — Reasoning tools em code review Go
- [[go-concurrency|Concurrency]]
- [[go-context|Context]]
- [[go-data-structures|Data Structures]]
- [[go-declarations|Declarations]]
- [[go-defensive|Defensive]]
- [[go-documentation|Documentation]]
- [[go-error-handling|Error Handling]]
- [[go-functions|Functions]]
- [[go-generics|Generics]]
- [[go-interfaces|Interfaces]]
- [[go-linting|Linting]]
- [[go-logging|Logging]]
- [[go-naming|Naming]]
- [[go-packages|Packages]]
- [[go-performance|Performance]]
- [[go-style-core|Style Core]]
- [[go-testing|Testing]]