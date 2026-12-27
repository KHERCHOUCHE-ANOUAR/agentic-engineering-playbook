---
applyTo: "**/*.{ts,tsx}"
---
- Strict TypeScript. Server Components by default; `"use client"` only for interactivity.
- Next.js 16+: check `node_modules/next/dist/docs/` for APIs that changed; wrap dynamic hooks in `<Suspense>`.
- Centralise API calls in `src/lib/api.ts`; handle loading, error and empty states in the UI.
