# Security Policy

## Supported versions

LAW-GPT is a research project under active development. Security fixes are
applied to the `main` branch and the live deployment. There are no
long-term-supported release branches yet; the first tagged release is
planned as `v1.0.0` (see `CHANGELOG.md`).

| Version | Supported |
|---|---|
| `main` / live demo | ✅ |
| Older commits / forks | ❌ |

## Reporting a vulnerability

**Please do not open a public issue for a security vulnerability.**

Report privately by email to the maintainer:

- **Email:** nivedhbhat15@gmail.com
- **Subject:** `[LAW-GPT security] <short description>`

Please include:

- What the issue is and where (file, endpoint, or deployment URL)
- Steps to reproduce, or a proof of concept
- What an attacker could achieve (data exposure, key leakage, …)
- Your suggested fix, if you have one

You should receive an acknowledgement within a few days. This is a
single-maintainer research project, so please allow reasonable time for a
fix before any public disclosure, and we will credit you in the fix commit /
release notes unless you prefer to stay anonymous.

## Scope — things we especially want to hear about

- API keys, tokens, or `.env` values exposed in the repo, logs, or responses
- User-uploaded documents (judgments, contracts) leaking between users or
  being stored/logged beyond the session
- Prompt-injection paths that make the system emit fabricated citations as
  if verified, or bypass the hallucination firewall
- Authentication/authorisation flaws in any deployed endpoint
- Dependency vulnerabilities with a realistic exploit path in this codebase

## Out of scope

- The model giving a wrong or incomplete legal answer (that is a quality
  bug — please file it publicly with the bug-report template; it helps
  everyone)
- Rate-limit / denial-of-service reports against free-tier demo hosting
  with no other impact
- Issues in third-party services (hosting, vector store, LLM providers)
  that LAW-GPT merely calls — report those to the provider

## Handling of user data

- Never commit user data, uploaded documents, chat logs, or memory files to
  this repository.
- Contributors must use their own API keys locally via `.env` (git-ignored);
  `.env.example` contains placeholder names only.
- If you discover committed secrets or personal data in the repo history,
  treat it as a vulnerability and report it privately using the route above
  so keys can be rotated before public discussion.

## A note on legal content

Security here also means *epistemic* security: a fabricated citation is a
harm. If you find a reliable way to make LAW-GPT invent cases or sections,
that report is welcome through either the private route above or a public
bug report — your choice.
