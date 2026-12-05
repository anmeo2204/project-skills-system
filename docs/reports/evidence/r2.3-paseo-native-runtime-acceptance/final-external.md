The search page rendered without results. I'll try the API.
Results come from the skills.sh public catalog API (`https://skills.sh/api/search?q=go%20testing`). I made read-only requests and changed no files. The API returns a source repo for each skill, not a separate publisher field. I'm treating the GitHub owner in the source as the publisher.

Skills that match "go testing":

| Skill | Publisher (owner) | Source locator | Installs |
|---|---|---|---|
| golang-testing | samber | `samber/cc-skills-golang/golang-testing` | 47,562 |
| golang-testing | affaan-m | `affaan-m/ecc/golang-testing` | 17,058 |
| go-testing | cxuu | `cxuu/golang-skills/go-testing` | 1,551 |

Other results from the same query, which are only loosely related:
- `mattpocock/skills/tdd` (general TDD, 1,322,761 installs)
- `cap-go/capgo-skills/capacitor-testing` (Capacitor, not Go, 1,473 installs)
- `samber/cc-skills-golang/golang-security`, `golang-database`, `golang-cli`, `golang-popular-libraries` and `golang-grpc` (Go, but not about testing)

I didn't open the skill pages or read the skill contents. I didn't check security audits or whether the skills are any good. The listed names and sources are the API's output as returned.
