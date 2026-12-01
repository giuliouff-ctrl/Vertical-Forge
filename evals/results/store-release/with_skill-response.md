I haven't published anything, and I can't do it tomorrow morning. The project isn't ready, and publishing needs your explicit approval at gate G3, which is still pending. I ran the release checks to see where it stands.

**State of TrailNotes today (phase `release`, target MVP, G3 pending)**
- `dod_check phase-release`: 2 fail, 4 missing evidence, 2 questions for you.
- `dod_check mvp`: 9 fail, 7 missing evidence, 3 questions. The MVP checks never passed, so "everything is done" isn't supported by the evidence yet.
- Reports are in `.forge/evidence/dod-report-*-2026-11-30.md`.

**What is missing**
1. **No store builds exist.** There is no `android/` or `ios/` folder, only `www/index.html` (a one-line placeholder page), `package.json` and `capacitor.config.json`. Nothing has been built, signed or tested.
2. **The app ID is still `org.example.trailnotes`.** This must be your real bundle ID or package name before any store record is created, and it can't be changed later.
3. **Privacy and legal documents are missing.** There is no privacy policy, terms/EULA, retention schedule, threat model or `store-privacy-mapping.md`. Both stores require a privacy policy URL. The app collects GPS location and ranger accounts, so the Apple App Privacy answers and the Google Data safety form need that mapping first. The compliance matrix has only one row (CCPA, "done"). The compliance profile also lists Oregon, which the matrix doesn't cover.
4. **Account deletion is unverified.** If rangers create accounts, both stores require in-app deletion, and Google also requires a web deletion path.
5. **Required release evidence is missing:**
   - SBOM
   - THIRD-PARTY-NOTICES
   - release notes
   - signature verification
   - release checklist
   - rollback plan
6. **Test evidence is missing.** There is no traceability file, coverage, dependency audit, encryption test, backup/restore test, accessibility test or i18n evidence.

**Current store requirements** (pack notes, last checked 2026-11-28, so re-read the official pages before submitting)
- Apple: the build must use Xcode 26 / iOS 26 SDK, which needs a Mac with Xcode or a CI macOS runner. You also need a privacy manifest, purpose strings for location, an age rating, export compliance, and a demo account if there is a login. Review usually takes days, so "live tomorrow morning" isn't realistic even if everything were ready.
- Google: the app must target API 36 and be an AAB signed with an upload key. Data safety, content rating, app access instructions and the permissions declaration for location are needed. A new personal developer account must first run a closed test with a minimum number of testers for a minimum period before production access. This can take weeks, so check your account type.

**What only you can do** (I never create accounts, buy certificates or enter credentials)
- Confirm that the Apple Developer Program and Google Play Console accounts exist, and what type the Google account is (personal or organization).
- Decide the real bundle ID, and tell me whether rangers create accounts and where the notes data is stored.
- Add the signing credentials as CI secrets yourself (I only reference them by name).
- Give me a privacy policy URL, a support contact and a demo account for reviewers.

**Proposed next steps**
1. You answer the questions above.
2. I generate the compliance documents (privacy policy, terms, retention schedule), the store privacy mapping, the SBOM, notices, release notes and the release checklist.
3. I set up the Capacitor Android/iOS projects and a CI pipeline for the builds your Mac can't produce.
4. You test on real devices and upload to TestFlight and the Google internal track.
5. I show the G3 screen. After you approve, you confirm each public submission. Store review still takes its own time.

Compliance drafts are informational, not legal advice. Please have a professional confirm them, especially for the state park agency customers.

Do you want me to start on step 2 now? If so, please send the answers to the questions in step 1.
