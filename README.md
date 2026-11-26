# Research Library

Public, evidence-backed thematic research published at <https://biotechvision.co.uk/research/>.

## Structure

```text
research/
├── index.html                         # Research library and report summaries
├── el-nino-commodities-2026.html        # Preserved v2 baseline and latest-monitor link
├── el-nino-commodity-monitor-2026-10-23.html # Latest El Niño monitor
├── el-nino-commodity-monitor-2026-10-09.html # Previous comparison monitor
├── el-nino-commodity-monitor-2026-09-28.html # Previous comparison monitor
├── energy-landscape-analysis-2026.html # Individual research report
├── optimizing-ai-systems-2026.html   # Individual research report
└── README.md
```

Each new report is a standalone HTML file placed beside `index.html`. Include these fields in its HTML head:

```html
<title>Article title</title>
<meta name="description" content="Concise decision-oriented summary.">
<meta name="evidence-cut-off" content="26 November 2026, 14:30 GMT">
```

The build creates the library card and links it to the article filename. Missing fields fail the build with the filename and field names. The existing curated cards and archive links are preserved.

## Added reports

- El Niño 2026–27: Forecast & commodity update (version 2; updated 22 August 2026)
- El Niño commodity monitor, 23 October 2026, compared with 22 October. Evidence cut-off is 14:35 BST. Official source listings were rechecked on 25 October with no newer commodity balance release found. Observed Indonesian dryness strengthened, but the stance remains watchlist and wait for physical proof.
- El Niño commodity monitor, 9 October 2026, retained as a comparison monitor.
- El Niño commodity monitor, 28 September 2026, retained as the comparison baseline.
- Energy Landscape Analysis: transmission framework for 2026–27
- Optimizing AI Systems: from silicon to useful cognitive work

Published research uses public sources and is general information, not personalised investment advice. Do not publish licensed sources, private paths, portfolio data, credentials, or internal working notes.

## Monitor updates

Keep each dated monitor available. The index lists each new monitor automatically when it has the required metadata. If the original article links to the latest monitor, update that link in the original article when appropriate. Preserve the original report's data cut-off and conclusions. Official climate probabilities and judgmental commodity scenarios must remain clearly labelled.

## Public report styling

Use the [BiotechVision public report design](https://github.com/rsalek/reports/blob/main/STYLE.md) and keep new articles as standalone HTML at the root. Run `sh scripts/build-research.sh` for a local preview. GitHub Pages runs the same build on every push to `main`.
