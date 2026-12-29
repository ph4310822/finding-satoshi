# eMule Early Line Verification Follow-up

A second eMule source mirror, `favoritejonny/Emule-Next`, was used for cross-checking. It is not the initial 2002 Merkur snapshot and contains extensive third-party libraries and later code, so it cannot be used to precisely reconstruct the original author's style; however, the project style still shows:

- `if (x)` at 96.4%, close to Bitcoin v0.1.
- `//` and `/*` counts are similar, less extreme than Bitcoin's pure `//`.
- 387 C-prefixed class names, 10,929 occurrences of `NULL`, and heavy use of Hungarian prefixes and `m_`, which partially overlap with Bitcoin's traditional Windows C++ conventions.
- Tabs at 43.5%, 4 spaces at 56.5%; type-side pointer spacing is only 4.5%, opposite to Bitcoin's type-side pointer orientation.
- 276 occurrences of `BOOL bFoo`, whereas Bitcoin primarily uses `bool fFoo`, a naming convention conflict.
- Allman brace ratio at 38.4%, lower than Bitcoin v0.1's ~55%.

**Updated Conclusion**: eMule's "core Windows C++ tradition" is indeed closer to Bitcoin than Rohrer, GNUnet, and others, but MFC, tabs, `BOOL bFoo`, pointer binding, and the European time zone still prevent it from being a strong candidate. Only if the original 2002–2003 Merkur release is obtained later would a precise re-scoring be warranted.
