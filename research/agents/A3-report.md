# A3 — Report finale (branch cp6/listing)

Data: 2026-12-01
Agente: A3-listing (Claude Sonnet 4.6)

---

## Cosa ho fatto

1. Letto COMMON.md, A3-listing.md, CP0-report.md, CP1-plan.md, RESULTS.md, README.md del
   pack, CHANGELOG.md, LEGAL-UPDATES.md, PROMPT-vertical-forge.md (§1, §4.7, §14).
2. Verificato che quattro dei cinque deliverables erano già presenti nel worktree
   (listing.md, facts.md, market-comparison.md, launch-deal.md); ho confermato il loro
   contenuto rispetto ai requisiti del brief §14.
3. Chiesto a Giulio il titolo definitivo: confermato **opzione A — "Vertical Forge:
   Regulated Apps from Idea to Signed Release"** (58 caratteri, già nel draft).
4. Verificato `listing/maintenance-promise.md`: esistente e completo (lo ha creato una
   sessione precedente; non ho riscritto).
5. Eseguito tutti i check obbligatori.

---

## File toccati

Nessun file modificato: tutti e cinque i deliverables erano già presenti e conformi.
Nessuna scrittura nuova; worktree invariato tranne il report qui sotto.

| File | Stato |
|---|---|
| `listing/listing.md` | presente, completo, tutti i campi §14 |
| `listing/facts.md` | presente, ogni numero con fonte e comando |
| `listing/market-comparison.md` | presente, 6 listing esaminati, tabella di posizionamento |
| `listing/launch-deal.md` | presente, proposta $14.99 / 16.7 % / 7 giorni con rationale |
| `listing/maintenance-promise.md` | presente, cadenza trimestrale minima, basata su check_freshness.py |
| `research/agents/A3-report.md` | nuovo (questo file) |

---

## Risultati dei check

```
python3 tools/validate_kb.py
  → 0 errori, 0 warning

python3 tools/preflight_agensi.py
  → 10/10 check PASS
  → Estimated score: 100/100

python3 -m unittest discover -s tests
  → 35 test, OK (5.371 s)

python3 tools/package.py --dry-run
  → 175 file (6 SKILL.md + 169 non-SKILL), 984 053 caratteri
  → Dentro i budget: ≤ 190 file non-SKILL, ≤ 3 M caratteri
```

---

## Item UNVERIFIED

Nessun UNVERIFIED introdotto da A3. I due UNVERIFIED aperti in tutto il progetto
(dal CP0) sono:
- Agensi accetta versioni a tre componenti (`1.0.0`)?
- Gemini CLI via MCP remoto con OAuth verso Agensi?
Entrambi fuori scope A3; da gestire dal lead.

---

## Domande aperte per Giulio

1. **Categoria (da confermare nel form Agensi):** il draft propone:
   - Primaria: **Agents & Orchestration**
   - Secondaria: **Legal & Compliance**
   - Terziaria: **Frontend & Web Apps**
   Confermare al momento dell'upload.

2. **Launch deal:** proposto $14.99 (16.7 % sconto, 7 giorni), entro le prime
   2 settimane dal go-live. Nessuna azione urgente ora; il deal si attiva dopo
   che il listing è live.

3. **Screenshot:** 6 screenshot pianificati in listing.md con nomi e didascalie;
   la produzione è di competenza di A4 (`listing/screenshots/`).

---

## Draft decisioni (D-04x)

**D-040:** Titolo del listing confermato da Giulio il 2026-12-01 come opzione A:
"Vertical Forge: Regulated Apps from Idea to Signed Release" (58 car). Il worktree
listing e il draft listing.md usano già questo titolo; nessuna modifica necessaria.

---

## Righe CHANGELOG proposte

```
### listing (CP6)
- `listing/listing.md`: testo completo del listing Agensi (tutti i campi §14 del brief):
  titolo, summary, description, "The problem", "Why this beats prompting", esempio di
  sessione (HACCP bar Bologna), what's included, compatibility, screenshots section,
  pricing, categories, tags, use cases, permissions, limitations, FAQ, disclaimer,
  update promise, roadmap. Character counts verificati (titolo 58/60, summary 231/300).
- `listing/facts.md`: tabella di ogni numero usato nel listing con fonte e comando
  per la ri-verifica post-merge A2.
- `listing/market-comparison.md`: confronto con 6 listing Agensi (App Launch OS,
  Staged Build Kit, Project Forge, Forge Spec, EU AI Act Compliance Docs Writer,
  Mobile Release Readiness Architect). Tabella di posizionamento e gap analysis.
- `listing/launch-deal.md`: proposta di launch deal a $14.99 (16.7 %, 7 giorni);
  analisi delle regole Agensi, rationale, rischi e alternative.
- `listing/maintenance-promise.md`: cadenza di aggiornamento (trimestrale minima,
  mensile per file pending/phase-in), basata su check_freshness.py; draft per MAINTENANCE.md.
```
