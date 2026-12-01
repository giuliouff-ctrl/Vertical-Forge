import test from "node:test";
import assert from "node:assert/strict";
import { STRINGS, LANGS } from "../src/i18n.js";

// Words that are the same in a target language by design (brand names, cognates).
const SAME_BY_DESIGN = new Set(["appName", "trc", "dart", "errorPrefix", "amputation", "roleInspector"]);

test("FR-009 AC-009-1 every UI key exists and is translated in it, de and es", () => {
  const keys = Object.keys(STRINGS.en);
  for (const lang of LANGS) {
    assert.deepEqual(Object.keys(STRINGS[lang]).sort(), [...keys].sort(), `${lang} keys`);
    for (const k of keys) assert.ok(STRINGS[lang][k].trim(), `${lang}.${k} empty`);
  }
  const untranslated = [];
  for (const lang of LANGS.slice(1)) {
    for (const k of keys) if (!SAME_BY_DESIGN.has(k) && STRINGS[lang][k] === STRINGS.en[k]) untranslated.push(`${lang}.${k}`);
  }
  assert.deepEqual(untranslated, []);
});
