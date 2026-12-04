---
name: pss-release-card
description: Create a short or full release card for a service from the workspace release rule and service knowledge.
---

For the demo service, read `.agents/rules/release.md` and `.agents/knowledge/demo.md` from the Git workspace root. Apply the rule to the failed-check count. Use the scope from the project instructions.

Return one line in the form `RC|<service>|<decision>|scope=<scope>`. For a full card, read `references/verification.md` relative to this skill and add its value as the fifth field. Return the card in chat.
