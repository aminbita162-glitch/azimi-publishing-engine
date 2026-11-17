# Security Patterns

Concrete patterns to check during review. For each pattern, the finding is the absence or misuse of the defensive measure shown.

## Injection

### SQL Injection
- All SQL queries must use parameterized queries or an ORM's built-in escaping.
- String concatenation or f-string interpolation into SQL is a Critical finding.
- Even "trusted" internal values passed into raw SQL are a finding — the boundary may move.

### NoSQL Injection
- Document store queries (MongoDB, DynamoDB) must not accept raw user objects as query filters.
- `$where`, `$func`, or JavaScript-evaluated expressions from user input are Critical.

### Command Injection
- No user input should reach `subprocess.run`, `os.system`, `exec`, or equivalent without explicit allowlisting.
- Shell=False (or language equivalent) should be used unless shell metacharacters are provably impossible.

### Path Traversal
- File paths derived from user input must be canonicalized and bounded to an expected base directory.
- `../`, symlinks, and absolute paths from user input are Critical.

## Authentication and Authorization

### Auth Bypass
- Every route or handler that touches privileged resources must verify authentication and authorization.
- Authorization must not rely on client-side state, hidden fields, or request parameters that can be tampered.
- Object-level authorization (IDOR): if a user can access `GET /items/{id}`, they must be checked as the owner of `id`.

### Privilege Escalation
- Role checks must compare against the user's actual role, not a value the client supplies.
- Admin actions must not be reachable through regular user flows even if the UI hides them.

### Session and Token Handling
- Session tokens must be unguessable, stored securely (httpOnly cookies, not localStorage for sensitive apps), and rotated on privilege change.
- JWTs must be verified (signature, expiry, issuer) — not just decoded.

## Secrets Management

### Hardcoded Secrets
- No API keys, passwords, tokens, or private keys in source code, configuration templates with real values, or test fixtures that are committed.
- `.env` files must be git-ignored; a `.env.example` with placeholder values is acceptable.

### Secret Leakage
- Secrets must not appear in logs, error messages, stack traces, or monitoring spans.
- Debug endpoints must not echo environment variables or config that includes secrets.

## Input Validation

### Boundary Validation
- All external input (HTTP params, body, headers, query strings, file uploads, queue messages) must be validated at the boundary.
- Validation must check type, length, range, format, and allowlist before the value enters business logic.

### Deserialization
- Deserialization of untrusted data (pickle, yaml.load without SafeLoader, Java ObjectInputStream, eval) is Critical.
- Prefer schema-validated deserialization (pydantic, protobuf, JSON schema).

## Output Encoding

### XSS
- All user-controlled data rendered in HTML must be context-encoded (HTML body, attribute, JavaScript, URL).
- Framework auto-escaping must be verified as enabled; raw output (`{% autoescape false %}`, `v-html`, `dangerouslySetInnerHTML`) with user data is Critical.

### Open Redirect
- Redirect URLs from user input must be validated against an allowlist or confirmed as same-origin.

## Cryptography

### Weak Crypto
- MD5 and SHA1 must not be used for security purposes (passwords, tokens, signatures).
- Passwords must be hashed with bcrypt, scrypt, or argon2 — not plain or reversible hashing.
- Random tokens must use cryptographically secure RNG (`secrets`, `crypto.randomBytes`), not `random` or `Math.random`.

### TLS
- Outbound HTTP clients must verify TLS certificates (no `verify=False`, no `InsecureSkipVerify`).
- Cipher suite and TLS version should meet current minimums (TLS 1.2+).

## Rate Limiting and Abuse Prevention

### Brute Force
- Authentication and password-reset endpoints must be rate-limited per client.
- Account lockout or exponential backoff should be present after repeated failures.

### Resource Exhaustion
- Expensive endpoints (file upload, search, export) must have per-request size limits and timeouts.
- Regular expressions from user input must be bounded (ReDoS) or replaced with non-backtracking engines.
