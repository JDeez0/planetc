# Third-party assets and code

Every asset and vendored dependency gets a line. **Free / CC0 / CC-BY only** unless
the founder explicitly approves, and nothing with a billing trigger.

**Current count: zero.** No code, no fonts, no sounds, no icons. Nothing has been
downloaded, and per D-23 nothing will be until the build phase opens.

## Known future needs, with the constraint already researched

| What | Constraint | Status |
|---|---|---|
| **One typeface** (D-37) | Must cover the wordmark and every label in one family; must be licensable for an app binary. SF Pro may **not** be bundled (`research/SYSTEMS.md`) — OFL 1.1 or a paid mobile licence | not chosen |
| **Sound effects** (D-47) | CC0 or CC-BY only. **CC-BY-NC is not usable** in this app even if it never charges, because D-11 could change (`research/HAPTICS.md` §6) | not chosen, deliberately |
| **Icon set** | Apache-2.0 sets (Material Symbols) are safe; SF Symbols may not be used for app-store marketing art (`research/SYSTEMS.md`) | not chosen |
| **The five colourways** | Drawn, not licensed | not drawn |
| **Haptics** | No asset. Authored as AHAP files, which are ours | not authored |

## Rules

- No dependency without a reason that survives being written down.
- No SDK that a privacy manifest must describe, unless it earns its keep.
- Every row gets a licence and a date before the asset enters the repo.
