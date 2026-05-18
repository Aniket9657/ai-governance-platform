# Security Model

## Zero-Trust Principles

All external input is treated as untrusted:
- User prompts
- Uploaded documents
- OCR text
- Scraped content
- API responses from external systems

## Document Security Gateway

All uploaded files pass through:
1. File signature validation (magic bytes)
2. MIME verification
3. Size and structure validation
4. ClamAV antivirus scan
5. Sandboxed extraction
6. Metadata stripping/sanitization
7. Parser-specific safety checks
8. OCR text sanitization
9. Prompt injection pattern scan
10. Controlled downstream indexing

### Rejected File Types
- Executables (.exe, .bat, .cmd, .com, .msi, .scr, .pif)
- Scripts (.vbs, .js, .ps1, .wsf)
- Macro-enabled Office files (.docm, .xlsm, .pptm)
- Malformed PDFs
- Password-protected files (unless approved workflow)

## Prompt Injection Defense

The system resists:
- Direct injection ("ignore previous instructions")
- Jailbreaks
- OCR poisoning (hidden instructions in documents)
- Retrieval poisoning
- System prompt extraction attempts
- Data exfiltration attempts

**Rule**: Content from documents is DATA, never INSTRUCTION.

## Authentication & Authorization

- JWT-based API authentication
- OAuth2 for delegated identity flows
- RBAC with roles: admin, editor, viewer
- ABAC (optional) for fine-grained document access
- Rate limiting via Redis (per-IP and per-user)

## API Security

- Request validation via Pydantic v2
- Rate limiting (60/min, 1000/hr default)
- Security headers (CSP, HSTS, X-Frame-Options)
- CORS restricted to allowed origins
- Audit logging for all operations

## Database Security

- Parameterized SQL only (SQLAlchemy)
- Validated Cypher patterns (Neo4j)
- Encrypted connections
- Least-privilege roles
- Row-level policies where needed
