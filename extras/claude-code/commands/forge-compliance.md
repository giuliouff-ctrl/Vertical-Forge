---
description: Run a Vertical Forge compliance pass
argument-hint: [optional focus]
---

Load the Vertical Forge skill `forge-compliance` and run a compliance pass: update `.forge/compliance-profile.json` if the product changed, run the applicability script, update `.forge/compliance-matrix.md` and generate or refresh drafts. Remind the user it is not legal advice. Focus: $ARGUMENTS

The Vertical Forge pack root (`<pack root>`) is the folder named in the project's CLAUDE.md, default `.vertical-forge/`.
