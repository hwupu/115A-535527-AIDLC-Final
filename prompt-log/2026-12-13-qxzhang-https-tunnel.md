# HTTPS for second devices: allowed hosts for the Cloudflare Tunnel (#4)
- Date: 2026-12-13
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
「我用cloudflare的 <domain>，可以幫我解決這問題嗎」. The PO pasted Vite's "Blocked request. This host is not
allowed" message and a suggested fix (`allowedHosts` with the domain, plus `host: true`).

## Output summary
- `apps/web/vite.config.ts`: `server.allowedHosts` comes from `ALLOWED_HOSTS` (comma-separated; empty =
  localhost only). `docker-compose.yml` passes it to the web dev container; `.env.example` documents it.
- Demo: set `ALLOWED_HOSTS` in the demo env file and rebuilt the web container. Checked over the HTTPS address:
  the page (200), `/api/health`, creating a session, the `wss://` WebSocket, and deleting the session.
- `DECISIONS.md` entry: second devices use HTTPS through the tunnel; supersedes the 11-24 localhost-only deferral.

## Outcome
- Kept: Vite's host check, for every other host name.
- Changed: the domain is read from the environment instead of written into `vite.config.ts`, so it stays out of
  the repository.
- Rejected (and why): `host: true`. The dev server already listens on 0.0.0.0 (`vite --host 0.0.0.0`).
  Also not done: sending a recording through the domain. Another user's job was on the GPU at the time.
