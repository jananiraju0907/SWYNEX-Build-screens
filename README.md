# Task 02: Build screens (simulated field service booking)

Mobile-style prototype with list, detail and confirmation screens. **All data is synthetic.**

## Run
Open `index.html` in a browser (keep `data.js` and `logic.js` beside it).
Test inputs: `index.html?test=empty` and `index.html?test=missing`.

## Tools
HTML, CSS, JavaScript; Python with Playwright for testing; built with AI assistance (Claude).

## Workflow: original to output
`input/practice-data.csv` (unchanged original) -> `data.js` (working copy, same 24 records and 5 fields) -> screens.
The rules in `logic.js` continue the Task 01 flow. `test.py` writes screenshots and `output/validation-results.csv`.

## Screens
| List | Detail | Confirmation |
|---|---|---|
| ![](output/1-list.png) | ![](output/2-detail.png) | ![](output/3-confirm.png) |

## Assumptions and decisions
- `pending` -> `open` -> `closed`; `cancelled` is my addition and is not in the supplied data.
- Only pending and open bookings can be cancelled; only pending bookings can be confirmed.
- Missing values show as "Missing" and block actions. They are never filled in.
- `slot` is a time of day (no date or time zone). The list is grouped by it.

## Limitations
- Prototype only: changes are lost on reload; no login or server.
- No screen for creating a new booking.
- Tested in Chromium at 390 px width only.
