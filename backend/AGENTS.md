# Backend agent contract

Follow root `AGENTS.md`. Preserve `app.main:app`, `/api/v1` response contract, class mapping `{0: smoke,1: fire}`, original `.pt` checkpoint and Pixel xyxy output. Verify content type, image signature, dimensions, size, error response; do not expose untrusted exception details. Model load success is not correctness. Run `pytest` and a separate real-image smoke test. Avoid public deployment without auth/rate limiting/TLS and internal path redaction. No code modifications for documentation-only tasks.
