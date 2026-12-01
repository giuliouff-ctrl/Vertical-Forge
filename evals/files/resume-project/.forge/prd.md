# PRD — ColdChain Log

## Summary
Temperature and hygiene log for small food producers (bakeries, butchers) in Germany and Austria. Tablet app, offline-first, Bluetooth probe thermometers.

## Functional requirements
### FR-001 Record a fridge temperature
- AC-001-1: Given a fridge with limit 7 °C, When the reading is 8.5 °C, Then the app requires a corrective action before saving.
### FR-002 Daily HACCP report
- AC-002-1: Given a day with 12 readings, When the manager closes the day, Then a signed PDF report with all readings is stored.

## Calculations
### CALC-002 Mean kinetic temperature
- Source: to confirm (open assumption A-004)
- Test vectors: pending

## Non-functional requirements
- NFR-001: Works offline for 7 days.
- NFR-002: UI in German and English.

## Known gaps
- CALC-002 source not confirmed.
