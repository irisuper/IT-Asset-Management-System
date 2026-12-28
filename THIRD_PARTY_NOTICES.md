# Third-Party Notices

This project uses the following third-party software.

---

## Runtime Dependencies (Production)

### Frontend (Bundled in Production JavaScript)

#### xlsx (SheetJS) 0.18.5
- License: Apache-2.0
- Copyright: © SheetJS LLC
- Source: https://github.com/SheetJS/sheetjs
- **Important**: Version 0.18.5 is licensed under Apache-2.0.
  Versions ≥ 0.19.0 use a commercial license and are **NOT** used in this project.

#### @zxing/text-encoding 0.9.0
- License: Unlicense OR Apache-2.0
- Source: https://github.com/nicktindall/zxing-text-encoding
- Note: Dual-licensed. We use it under the terms of Apache-2.0.

#### adler-32, cfb, codepage, crc-32, frac, ssf, wmf, word (xlsx dependencies)
- License: Apache-2.0
- Copyright: © SheetJS LLC
- Source: https://github.com/SheetJS

#### detect-libc 2.1.2
- License: Apache-2.0
- Source: https://github.com/lovell/detect-libc
- Note: Transitive dependency used at runtime.

### Backend (Python Runtime)

#### psycopg 3.3.4
- License: LGPL-3.0-only
- Copyright: © Federico Di Gregorio, Daniele Varrazzo, and contributors
- Source: https://github.com/psycopg/psycopg
- **Important**: This project uses psycopg v3 as the database driver for PostgreSQL.
  Under LGPL, users may replace this library with a compatible version without
  requiring source disclosure of this project (dynamic linking exception).

#### psycopg2-binary 2.9.12
- License: LGPL with exceptions
- Copyright: © Federico Di Gregorio, Daniele Varrazzo, and contributors
- Source: https://github.com/psycopg/psycopg2
- Note: Included as a fallback for tools that may still use the v2 API.
  Under the LGPL exception, users may replace this library without
  requiring source disclosure of this project.

#### bcrypt 5.0.0
- License: Apache-2.0
- Source: https://github.com/pyca/bcrypt

#### cryptography 48.0.0
- License: Apache-2.0 OR BSD-3-Clause
- Source: https://github.com/pyca/cryptography
- Note: We use it under the terms of Apache-2.0.

#### python-multipart 0.0.27
- License: Apache-2.0
- Source: https://github.com/andrew-d/python-multipart

#### rsa 4.9.1
- License: Apache-2.0
- Copyright: © Sybren A. Stüvel
- Source: https://github.com/sybrenstuvel/python-rsa

#### tzdata 2026.2
- License: Apache-2.0
- Source: https://github.com/python/tzdata

#### certifi 2026.4.22
- License: MPL-2.0
- Source: https://github.com/certifi/python-certifi
- Note: Transitive dependency (used by httpx).

#### greenlet 3.5.0
- License: MIT AND PSF-2.0
- Source: https://github.com/python-greenlet/greenlet
- Note: Dual-licensed. Transitive dependency of SQLAlchemy.
  ⚠️ **待人工核实**：PSF-2.0 组合许可证的具体条款未完全核实，请参考上游项目 LICENSE 文件。

#### typing_extensions 4.15.0
- License: PSF-2.0
- Source: https://github.com/python/typing_extensions

#### numpy 2.4.4
- License: BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0
- Source: https://github.com/numpy/numpy
- Note: Multi-licensed. Transitive dependency of pandas.
  ⚠️ **待人工核实**：组合许可证中 Zlib 和 CC0-1.0 部分的具体范围未完全核实。

#### sortedcontainers 2.4.0
- License: Apache 2.0
- Source: https://github.com/grantjenks/python-sortedcontainers

---

## Development Dependencies (Test / Build)

### Frontend (Build-time Only)

#### lightningcss 1.32.0
- License: MPL-2.0
- Source: https://github.com/parcel-bundler/lightningcss
- Note: Used as an internal dependency of Tailwind CSS v4 during build only.
  **Not** included in the production JavaScript bundle.

#### caniuse-lite 1.0.30001757
- License: CC-BY-4.0
- Copyright: © Alexis Deveria and contributors
- Source: https://github.com/browserslist/caniuse-lite
- Note: Used by build tooling (browserslist) only. **Not** included in the production bundle.

#### aria-query 5.1.3
- License: Apache-2.0
- Source: https://github.com/A11yance/aria-query
- Note: Development dependency (@testing-library).

#### baseline-browser-mapping 2.8.32
- License: Apache-2.0
- Source: https://github.com/browserslist/baseline-browser-mapping

#### human-signals 5.0.0
- License: Apache-2.0
- Source: https://github.com/ehmicky/human-signals

#### xml-name-validator 5.0.0
- License: Apache-2.0
- Source: https://github.com/jsdom/xml-name-validator

### Backend (Test-only)

#### hypothesis 6.152.4
- License: MPL-2.0
- Source: https://github.com/HypothesisWorks/hypothesis
- Note: Test framework (pytest plugin).

---

## Important Notes

1. **LGPL Dependencies**: This project uses psycopg (v2 and v3) under LGPL.
   Both are linked as independent libraries. Under the LGPL exception, users
   may replace these libraries with compatible versions without requiring
   source disclosure of this project.

2. **Apache-2.0 Dependencies**: Some dependencies (SheetJS 0.18.5, bcrypt, etc.)
   require attribution and notice. We acknowledge their use in this document.

3. **Build-time vs Runtime**: Dependencies marked "build-time only" (lightningcss,
   caniuse-lite, etc.) are not included in the production distribution and do not
   impose runtime legal obligations beyond their use during development.

4. **Verification**: License information was verified on 2026-12-28 from package
   metadata and upstream repositories. For the most current license terms, refer
   to the original project repositories.

5. **待人工核实项**：
   - greenlet PSF-2.0 组合许可证的具体条款
   - numpy Zlib 和 CC0-1.0 部分的具体范围
   - 所有标记为"待人工核实"的条目需由法律顾问或开源合规专家确认

---

For questions about third-party licenses, please open an issue on the
[project repository](https://github.com/iri5y/IT-Asset-Management-System).
