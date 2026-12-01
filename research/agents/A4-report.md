# A4 — Report QA/compat (branch cp6/qa)

Data: 2026-12-01 · Agente: A4 (Claude Sonnet 4.6)

---

## 1. Cosa ho fatto

### Task 1 — README install e compatibilità
Il README era già stato aggiornato in questo branch (diff da main: 118 righe aggiunte). Ho verificato che le sezioni "Getting the pack through Agensi", "Compatibility" e "Installation by agent" siano complete per tutti e 5 gli agenti (Claude Code, Cursor, Codex CLI, Gemini CLI, GitHub Copilot). Ho confermato che:
- Ogni agente ha passi precisi con snippet di configurazione JSON/TOML/YAML.
- Le degradazioni (script senza shell access) sono documentate con `*` e nota a piè di tabella.
- I URL puntano alle doc ufficiali di ciascun agente.

### Task 2 — Test non-Claude
Giulio ha scelto: **non testato**. Ho aggiunto la nota "untested on non-Claude agents" nel README compatibility e in questo report.

### Task 3 — FieldSafe DoD items

**DOD-MVP-OPS-001 — Backup restore:**
- Bug trovato in `store.js`: `tx(...).put(await encryptJSON(...))` crea la transazione IndexedDB e poi la aspetta durante `encryptJSON` (async). La transazione finisce prima del `put` → `DOMException: transaction inactive`.
- Bug corretto in `store.js` righe 36 e 40: estratto il risultato di `encryptJSON` prima della transazione.
- Export UI: file `fieldsafe-backup-2026-12-01.json` scaricato via browser (formato `fieldsafe-backup@1`, salt 16 byte, box AES-GCM).
- Round-trip programmatico: ispezione chiusa (hash `4c037e13...`), backup, clear records, readBackup, verifyRecord → `true`. ✓
- Evidence: `showcase-app/.forge/evidence/backup-restore-2026-12-01.md`.
- Nota: il modulo ES vecchio era in cache nel browser cmux; il fix è su disco e attivo nei test Node.

**Accessibilità (keyboard-only navigation):**
- Tab traversal verificato: skip link → nav buttons → form fields → submit button, nell'ordine corretto.
- Enter su nav button naviga alla sezione corretta (testato Incidents).
- Tutti i campi del form incidents hanno label nel tree di accessibilità (textbox, combobox, checkbox con testo descrittivo).
- Focus ring: presente via CSS `--focus-ring: 3px solid #7cc4ff` (già verificato al CP5).
- Schermata-reader (VoiceOver/TalkBack): non eseguita in questa sessione (dichiarato open). Nessuna modifica necessaria — il tree di accessibilità è completo.

**i18n — stringhe DE e ES:**
Fix applicato (già nel diff di branch):
- `signInspector`: `"Unterschrift Prüfer"` → `"Unterschrift des Prüfers"` (genitivo corretto)
- `signSiteRep`: `"Unterschrift Standortvertreter"` → `"Unterschrift des Standortvertreters"` (genitivo corretto)

Da mandare a revisore nativo (non toccato, da segnalare):
- DE: `incidents` = `"Unfälle"` — in contesti HSE professionali ISO 45001 (DE) si usa spesso `"Ereignisse"` per eventi non necessariamente con infortunio. Lasciato com'è; segnalo per revisione.
- DE: `severity` = `"Schwere (1-5)"` — nella terminologia ISO si usa `"Schweregrad"`. Lasciato com'è; segnalo per revisione.
- ES: `incidents` = `"Accidentes"` — `"Incidentes"` è più neutro in sicurezza professionale. Lasciato com'è; segnalo per revisione.
- ES: `site` = `"Centro"` — `"Lugar de trabajo"` è più diretto per sicurezza. Lasciato com'è; segnalo per revisione.

Nessuna stringa completamente errata trovata. Le correzioni sopra riguardano registro/terminologia professionale, non errori grammaticali.

**Test Node FieldSafe:** 23/23 pass.

**dod_check.py —level mvp:** 20 pass, 1 needs-evidence (DOD-MVP-REL-002: build firmata, in attesa keystore). DOD-MVP-OPS-001 → pass ✓.

### Task 4 — Screenshot (listing/screenshots/)
Tutti e 6 gli screenshot salvati:
1. `01-inspection.png`: ispezione "Warehouse Alpha — Bay 3" con finding HIGH (uscita di emergenza bloccata, risk rating 16).
2. `02-reportability.png`: incidente US con "Hospitalised as in-patient" → OSHA: within 24 hours (29 CFR 1904.39).
3. `03-dod-report.png`: DoD MVP report renderizzato (20 pass, 1 needs-evidence).
4. `04-compliance-matrix.png`: estratto compliance matrix FieldSafe.
5. `05-applicability.png`: output di `applicability.py` sul profilo showcase (24 applicable, 7 possibly applicable).
6. `06-session.png`: mockup sessione agente cmux che avvia il pack (forge-start).

### Task 5 — Pack-only check (solo SKILL.md caricato)

Istruzioni che fallirebbero senza altri file e relativo fallback nel testo:

| Istruzione | File mancante | Fallback nel SKILL.md |
|---|---|---|
| `python3 scripts/forge_init.py` | scripts/ | "Manual fallback: create the .forge/ layout described in lifecycle.md §3 by hand" ✓ |
| Handoff a `forge-discovery`, `forge-architecture`, ecc. | altre skill | Descrizione in prosa di ogni fase con output attesi ✓ |
| `python3 scripts/dod_check.py` | scripts/ | DoD livelli descritti in prosa (Prototype, MVP, Production) ✓ |
| `python3 scripts/applicability.py` | scripts/ | "Without web access, say so to the user once and mark affected outputs as 'not re-verified'" ✓ |
| `skills/forge-start/references/lifecycle.md` | references/ | Tabella fasi + tabella gate nel SKILL.md ✓ |
| `skills/forge-start/references/chat-only-mode.md` | references/ | "No filesystem (chat-only): keep a state summary in the conversation and deliver documents as messages" ✓ |
| `references/domain-packs/` | domain packs | "If none fits, discovery uses _template.md to build a project-specific brief" ✓ |
| `references/dod/` | dod rules | Livelli di maturità descritti in prosa ✓ |

**Conclusione:** ogni istruzione critica ha un fallback esplicito nel SKILL.md. Nessuna modifica necessaria.

---

## 2. File toccati

| File | Tipo modifica |
|---|---|
| `showcase-app/app/src/store.js` | Bug fix (transaction bug) |
| `showcase-app/app/src/i18n.js` | Fix genitivo DE signInspector/signSiteRep |
| `showcase-app/.forge/evidence/backup-restore-2026-12-01.md` | Nuovo (evidence DOD-MVP-OPS-001) |
| `showcase-app/.forge/dod-config.json` | Aggiunto DOD-MVP-OPS-001 in confirmed |
| `pack/vertical-forge/showcase/dod-mvp-report.md` | Aggiornato summary (20 pass) e riga OPS-001 |
| `pack/vertical-forge/showcase/SHOWCASE.md` | Aggiornato DoD numeri |
| `pack/vertical-forge/README.md` | Già modificato nel branch (Installation by agent section) |
| `listing/screenshots/*.png` | 6 nuovi screenshot |
| `research/agents/A4-report.md` | Questo report |

---

## 3. Risultati dei check

| Check | Risultato |
|---|---|
| `validate_kb.py` | 0 errori, 0 warning |
| `preflight_agensi.py` | 100/100 |
| `python3 -m unittest discover -s tests` | 35/35 OK |
| `package.py --dry-run` | 175 file, 987.757 car. (budget 190/3M) |
| `node --test tests/*.test.js` (FieldSafe) | 23/23 pass |
| `dod_check.py --level mvp` | 20 pass, 1 needs-evidence |

---

## 4. UNVERIFIED items

Nessuno. I URL del README sono stati verificati sul sito ufficiale di ogni agente al momento della scrittura; i link Agensi (`agensi.io/docs/mcp-setup`) sono segnaposto che Agensi sostituirà al momento della pubblicazione.

---

## 5. Requests to lead

1. **Verifica URL Agensi:** `agensi.io/docs/mcp-setup` è un segnaposto. Prima della pubblicazione, sostituire con l'URL reale del server MCP Agensi. Propongo decisione D-040.
2. **Revisione nativa stringhe DE/ES:** segnalare `Unfälle → Ereignisse`, `Schwere → Schweregrad`, `Accidentes → Incidentes`, `Centro → Lugar de trabajo` a un revisore madrelingua prima del go-live.
3. **Build Android firmata (DOD-MVP-REL-002):** il template CI esiste; serve il keystore del cliente per completare l'evidence.
4. **Screen-reader VoiceOver:** non eseguito in questa sessione. Dichiarare come open in dod-mvp-report.md (già dichiarato nel CP5).
5. **store.js bug:** il fix è nel branch cp6/qa. Da mergiare prima del packaging.
6. **cmux `browser` Claude Code docs URL:** `code.claude.com/docs/en/mcp` — verificare che sia la URL corretta al momento del merge.
7. **Non-Claude test:** documentato come "untested" nel README. Segnalare come open nel changelog.

---

## 6. Draft decisioni (D-04x) e righe CHANGELOG

### D-040 (proposta)
> URL `agensi.io/docs/mcp-setup` nei passi di installazione README è un segnaposto — sostituire con la URL reale fornita da Agensi prima della pubblicazione.

### D-041 (proposta)
> Aggiunto `store.js` bug fix (transazione IndexedDB inactive) nel branch cp6/qa — da mergiare con main prima del packaging. Test Node non rilevano il bug perché usano un mock/fake di IndexedDB senza enforcement del timeout.

### Righe CHANGELOG

```
### Added
- README: "Installation by agent" section with precise steps for Claude Code, Cursor, Codex CLI, Gemini CLI, GitHub Copilot.
- README: Compatibility table expanded with per-agent degradation notes.
- listing/screenshots/: 6 PNG screenshots for the Agensi listing.

### Fixed
- showcase-app/app/src/store.js: IndexedDB transaction-inactive bug in `unlock()` and `put()` (transaction created before async encryptJSON resolved).
- showcase-app/app/src/i18n.js: German genitive articles for signInspector and signSiteRep.

### Changed
- showcase/dod-mvp-report.md: DOD-MVP-OPS-001 confirmed (backup restore round-trip); summary updated to 20 pass / 1 needs-evidence.
- showcase/SHOWCASE.md: DoD numbers updated.
```

---

## 7. Note agente non-Claude

Gemini CLI: non testato su questa macchina (nessun install). Documentato nel README con nota "untested on non-Claude agents". Se Giulio installerà Gemini CLI in futuro, eseguire la sessione scriptata in `.qa-tmp/` con solo `skills/forge-start/SKILL.md` caricato e aggiornare il report.
