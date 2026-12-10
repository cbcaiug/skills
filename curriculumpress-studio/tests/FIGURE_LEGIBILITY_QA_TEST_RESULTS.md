# Figure Legibility QA — Test Results

Calculator/package coverage, not visual sign-off for an individual Biology figure.

| Test | Coverage |
|---|---|
| R1 | Photo 300 effective PPI both axes |
| R2 | Photo below 300 PPI |
| R3 | Diagram 600 PPI threshold |
| R4 | Both axes pass |
| R5 | Invalid dimensions rejected |
| R6 | Vector not treated as raster |
| R7 | Studio validator checks new standard/register |
| R8 | CI executes calculator tests |

Unit tests and static validation are configured in GitHub Actions. CI result is authoritative; this file does not claim the workflow has run. No actual Biology figure was visually inspected by this package change.
