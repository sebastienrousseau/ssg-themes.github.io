# Changelog

## [1.0.0] - Unreleased

### Changed

- The sample is now a small accountancy practice instead of a
  bank-statement parser library: new home page (filing diary, service
  tiles, onboarding steps), service pages for bookkeeping and VAT,
  year-end accounts, tax returns, payroll and advisory, a services hub,
  pricing and contact. The old pages redirect to the closest new one.
- JSON-LD describes the practice (`AccountingService`), each service
  (`Service`), breadcrumbs and FAQs (`FAQPage`) instead of a software
  application.
- Type is the Skeletonic system stack; the Inter and JetBrains Mono
  files and their preload are removed.
- Header, panel and mode-toggle icons are beonux glyphs.

### Added

- A site-tier theme for a bank-statement parser library on the PRISM
  design: a mega-menu shell, a product home page, content pages and a
  404, with English sample pages and images served only from
  cloudcdn.pro.
- Every site-specific value (name, origin, social image, publisher,
  software facts, source and package links, footer lines and the home
  page copy) is read from page front matter; see README.md.
