# Pre-commit Hooks

## Hooks

### comment-keywords

Detects forbidden keywords in code comments to prevent accidental commits of work-in-progress markers or sensitive notes.

**Default behavior:** Searches for `DONOTCOMMIT` in comments.

**Supported languages:**
- Python (`.py`) - uses tokenizer for accurate comment detection
- JavaScript/TypeScript (`.js`, `.ts`)
- Rust (`.rs`)
- C/C++ (`.c`, `.cpp`, `.h`, `.hpp`)

**Usage:**

Add to your `.pre-commit-config.yaml`:

```yaml
- repo: https://github.com/yourusername/pre-commit-hooks
  rev: v0.1.0
  hooks:
    - id: comment-keywords
```

**Custom search terms:**

```yaml
- repo: https://github.com/yourusername/pre-commit-hooks
  rev: v0.1.0
  hooks:
    - id: comment-keywords
      args: ['--search', 'TODO', '--search', 'FIXME', '--search', 'DONOTCOMMIT']
```


