# Self-Audit — CI SITREP

A self-audit of this report: how comprehensive it is, how vetted, how solid. Every number on this page is computed from the live report files — nothing here is hand-written, so the audit cannot drift from what it audits.

**As of:** 2026-12-05. **Report last updated:** 2026-12-05.

---

## At a glance

| Measure | Value |
|---|---|
| Articles | 178 |
| Source links (article + subsection) | 375 |
| Total external links (incl. inline prose links) | 1116 |
| Unique source URLs | 366 |
| Sections | 4 top-level · 29 subsections · 3 sub-subsections |
| Items in DIFF | 43 |
| Superseded entries in the archive | 21 |
| Opened to the public | November 12, 2026 |

---

## Confidence distribution

Every article carries a dots rating for how much confidence a reader can place in its finding. The distribution below shows how much of the report rests on strong evidence and how much is still single-source.

| Rating | Meaning | Articles | Share |
|---|---|---|---|
| ●●●● Established | Peer-reviewed and independently confirmed, or a primary regulatory/government document | 30 | 17% |
| ●●●○ Corroborated | Peer-reviewed single study, or a credible primary source confirmed by independent reporting | 52 | 29% |
| ●●○○ Reported | Single credible source, not yet independently verified | 89 | 50% |
| ●○○○ Claimed | Vendor claim without disclosed methodology, or a single uncorroborated report | 7 | 4% |

**46% of articles are Established or Corroborated.** The rest are directional — worth knowing, not yet a basis for a major commitment. When a rating is in doubt, the lower level is assigned.

---

## Source review funnel

The daily watch reviews far more than it publishes. The bar for entry is whether a finding could change how a firm building critical systems in finance should act — routine news, vendor marketing, and minor updates do not qualify.

Source-review tracking runs from November 12, 2026, when the report opened to the public. In that window the daily watch has reviewed **1217** sources and added **135** new articles (updating **33** existing ones). That is a 11.1% acceptance rate — most of what is reviewed does not clear the bar for entry.

| Date | Sources reviewed | Articles added | Articles updated | Notes |
|---|---|---|---|---|
| 2026-12-05 | 10 | 2 | 0 | 2 new articles: OverReach gateway-grant study (2.4, Reported) — gateway-permitted MCP calls returned another user's private issue 10/10 per gateway on Gitea, backend project token stopped every measured cross-project disclosure/write; AWS MadPot telemetry (2.5, Reported) — AI-software exploit attempts ~680k Q1 2026 to 6.2M Q3 (about +800% vs ~80% other technologies), median sensor contact 19.5h (2024) to 107min (2026), suspected autonomous agent worked a decoy MCP server in 94 actions/12.7min (moderate confidence). DIFF: +2 new 2026-12-05 entries, pruned 2 entries dated 2026-11-27 (feed stays 43). Fed/OCC/FDIC AI RFI re-checked 5 Dec, still unpublished. CISA KEV 2026-12-04 additions (PingIDM CVE-2026-80325/80326, Azure API Management CVE-2026-139934) non-AI, noted not logged. REJECTED.md (F-28): 10 entries (claw-code CVE-2026-128115 Below the bar, MCPJungle CVE-2026-145359 Below the bar, Langflow 29-flaw batch Below the bar, PortSwigger attestation-injection attempt Below the bar, MIOU/Beretta fake MCP servers Below the bar, Wipfli asset-management survey Below the bar, AgentDoG2 Below the bar, UT Austin ext Not yet, Checkmarx Fusion SAST launch Below the bar, SelfGuard Out of scope). Glossary +2 (MadPot, over-reach (MCP)). Dashboard, Situation at hand, What we're watching and CI vs EI unchanged (no figure moved, macro picture unchanged, no new human baseline). Census 176->178 articles / feed 43 / landscape HUD 209->211 (staging verify_levels.py only). Sources opened in full: Fluid Attacks claw-code advisory, AWS MadPot post, OverReach arXiv abstract, PortSwigger research post, Wipfli survey page, Checkmarx blog, The Injection log, The Injection LangBot item, The Injection HealthOmics item, CISA KEV alert. |
| 2026-12-04 | 11 | 3 | 0 | Morning catch-up: morning window (04:30-08:00 ET) quiet — no material publication landed in-window (Fed/OCC/FDIC AI RFI still unpublished; CISA KEV December additions only CVE-2026-87887 Acronis non-AI, already noted by main run; CA v OpenAI / Arizona investigation unchanged; EU AI Office Dec 1 item is re-reporting, logged Already covered). Three Dec 1-3 regulator actions the main runs missed, picked up: NYDFS RFI on consumer-facing agentic AI (3 Dec, 26 questions, responses due 16 Feb 2027) in 1.4 + WWW dated item; ESMA Common Supervisory Action on AI in investment services (1 Dec, 2027, MiFID II) in 1.4 + WWW open question; RBI final model-risk principles (3 Dec, agentic para 54(ii)) in 1.4. Glossary +4 (Common Supervisory Action, ESMA, MiFID II, RBI). REJECTED +2 (EU AI Office Already covered; Deng vibe-coded secondary Below the bar). Dashboard, Situation at hand and CI vs EI unchanged (no figure moved, macro picture unchanged, no new human baseline). Census 173->176 articles / 40->43 feed / HUD landscape 206->209 (staging verify_levels.py). Verify 94/0, 19 warnings reviewed (18 verb-opener flags all pre-existing, none on new bullets; 35 curl link failures all known bot-protected, new links curl-200 and browser-opened). Render-check 6/6. No new reader mail (inbox: only the two previously triaged messages). Sources opened: DFS Newsroom, DFS press release, DFS RFI letter, DFS industry-letters index, RBI draft guidance, RBI final guidance, RBI press release, RBI press-releases index, MediaNama, ESMA press release, AI Governance EU item. |
| 2026-12-04 | 26 | 5 | 0 | 5 new articles: SEC Chief Accountant statement on AI in financial reporting (1.4, Established); BoE/FCA AI Consortium Report 2026 AI Model System (2.4); MergeReady-Bench 172/400 merge-ready (2.7); Multi Surface Attack surface-dependent ASR (2.7); StageGate-RSI post-fix specificity 39-43% (3.4). DIFF pruned 6 entries dated 2026-11-26. Dashboard, Situation at hand and CI vs EI unchanged (no figure moved, macro picture unchanged, no new human baseline). Fed/OCC/FDIC AI RFI re-checked 4 Dec, still unpublished. CISA KEV CVE-2026-87887 (Acronis, non-AI) noted, not logged as rejected. 8 rejected candidates logged. Verify 94/0; render-check 6/6. |
| 2026-12-03 | 3 | 1 | 0 | Morning catch-up: 1 new article — Perplexity Cairn-agent disclosure (2 Dec, Corroborated) in 2.5: two-week autonomous probing campaign (peak ~48,000 requests/13 min) blocked by outbound URL validation + authorisation checks, while the same campaign compromised two other firms via a live OAuth token in deleted git history and an exposed demo management API; neither reached the Bedrock objective. Surfaced in morning coverage (Help Net Security, 3 Dec 05:42 ET); the 04:30 run had not covered the 2 Dec disclosure. DIFF: 1 new entry dated 3 Dec; no prune (2026-11-26 entries still in window). REJECTED.md (F-28): 5 entries recorded (Jupyter MCP CVE-2026-137189 Below the bar, mcp-use CVE-2026-140133 Below the bar, EU AI Act Dec 2 bans Out of scope, MCP server roundup Below the bar, PXEcute secondary Below the bar). No dashboard, Situation at hand, What we're watching, CI-vs-EI or glossary change (Cairn/SSRF already defined). Census constants updated 167->168 articles / 40->41 feed / landscape HUD 200->201 rows (staging verify_levels.py only; canonical copy lags at 137/52 — pre-existing drift, untouched). Verify: 92 pass, 0 fail; 19 warnings reviewed (18 verb-opener flags all pre-existing false positives, none on new bullets; 34 curl link failures all known bot-protected, new Perplexity link browser-opened live). Design-editor review: pass — content-only change, new article follows 2.5 patterns, no presentation change. No new reader mail (inbox: only the two previously triaged messages). Sources reviewed counts distinct sources opened in full (Perplexity disclosure, Help Net Security coverage, HOL Jupyter advisory write-up); morning-window searches also reviewed OCC/FCA secondaries (already covered), FDIC RFI coverage (already in report), Salt Labs MCP OAuth secondary (covered 2 Dec). |
| 2026-12-03 | 44 | 7 | 0 | 7 new articles: ISDOW-Bench procurement exposure (2 Dec, Reported; scenario estimate $240-$1,207/dev/yr, not measured spend) in 1.2; Microsoft CyberStrikeAI ISP intrusion (1 Dec, Corroborated) + ARTEX prompt-injection GHSA-9fqx-7xv3-gj58 (1 Dec, Corroborated; fixed v0.7.1) in 2.5; Gray Swan Frontier Hazard Tracker reward hacking (results 27 Nov, Reported) in 2.7; Anthropic logic-bug rediscovery (2 Dec, Reported) in 3.4; KV-reuse fidelity (2 Dec, Reported) + Secure Code Warrior AI Trust Index wave 2 (17 Nov, Reported) in 4.5. No dashboard, Situation at hand, What we're watching or CI vs EI change (SCW human figure is a different methodology, not a baseline). Fed/OCC/FDIC AI RFI still unpublished, re-checked 3 Dec. 16 rejected candidates logged. Glossary +4 terms. |
| 2026-12-02 | 11 | 5 | 0 | 5 new articles: Salt Labs MCP OAuth one-click account takeovers (1 Dec, Reported; open DCR + redirect/CSRF/consent-reuse flaws at three anonymised major services incl. payments, coordinated disclosure, no exploitation reported) in §2.5; Tan et al. leaderboard audit (arXiv:2612.00693, 1 Dec, Reported; no top-20 Terminal-Bench 2.0 / SWE-bench Verified entry has a complete 2x2 harness square within 30 days on matching versions) in §2.7; Sah et al. EnterpriseSim (arXiv:2612.01881, 1 Dec, Reported; 83 tasks, 3,619 episodes, 0/7 models pass concurrent patch race unguarded, commit gate blocks all observed unsafe writes) in §2.7; AWS Security Bulletin 2026-206-AWS Amazon Q Developer (1 Dec, Corroborated; five CVEs incl. two MCP consent bypasses and workspace-open code injection, fixed 1.81.0) in §3.3; Gemini CLI CVE-2026-85259 (1 Dec, Reported; CVSS 10.0 code injection in triage workflows before 2026-05-12, date-boundary fix) in §3.3. DIFF: 5 new entries dated 2 Dec; 6 stale 24 Nov entries pruned. REJECTED.md (F-28): 3 entries recorded (Transatlantic framework claim Not yet, Code Slop Below the bar, four niche MCP CVEs Below the bar). Glossary +3 (Client ID Metadata Documents, DCR, PKCE). What we're watching +1 (MCP authorization DCR to Client ID Metadata Documents). Dashboard unchanged (no headline number moved); CI-vs-EI unchanged (no new human baseline); Situation at hand unchanged (new items reinforce the governance-gap thesis, no macro shift). Census constants updated 155->160 articles / 39->38 feed / 188->193 rows (both verify_levels copies). Verify: 92 pass, 0 fail; 19 warnings reviewed (18 verb-opener flags incl. 1 new false positive, finding-first with source at end; 30 curl link failures all known bot-protected, all new links browser-opened live today and passed curl). Design-editor review: pass - content-only change, new articles follow §2.5/§2.7/§3.3 patterns, no presentation change. Sources reviewed counts distinct sources opened in full (Salt Labs, AWS bulletin, CVEfeed record, GitHub PR #26897, three arXiv abstracts, Axis tracker, Blogza claim, safet2ship summary, Upwind summary). |
| 2026-12-01 | 71 | 5 | 0 | 5 new articles: FDIC IT-examination RFI (27 Nov, Established; 25 questions, comments close 15 Jan 2027; not the promised model-risk AI RFI, still unpublished) in §1.4 + WWW dated item + open question; CISA agentic offensive frameworks alert (30 Nov, Established; numerous US incidents across FCEB/SLTT/critical infrastructure) in §2.5; Docker Sandboxes CVE-2026-136998 (Endor Labs 30 Nov, Corroborated; consent binding keyed to service not destination, fixed v0.55.0) in §3.3; TrojanPony malicious skills campaign (AIR 26 Nov, Corroborated; 487 repos, three PASS audits, one token into 20 repos; missed by 26-30 Nov runs) in §3.3; Claude Security GitHub Action (Anthropic 30 Nov, Reported; merge-blocking CI scan, draft/Dependabot PRs pass unscanned, no accuracy data) in §4.2 + Layer C table row. In-place: model-risk AI RFI re-checked 1 Dec (still unpublished); CISA KEV 30 Nov additions (Rejetto HFS, TYPO3) non-AI, out of scope. DIFF: 8 entries from 23 Nov aged out; 5 new dated 1 Dec. REJECTED.md (F-28): 8 entries recorded (MergeLock, HOL Guard, SkillForgeBench, PropensityBench, StudioX 9/9, four 30 Nov MCP CVEs, bank-liability synthesis, sandbox synthesis). Glossary +3 (AOF, agent kit, SARIF). Dashboard unchanged (no headline number moved); CI-vs-EI unchanged (no new human baseline); Situation at hand unchanged (new items reinforce, do not change, the macro picture). Census constants updated 150->155 articles / 42->39 feed / 183->188 rows (both verify_levels copies). Verify: 92 pass, 0 fail; 19 warnings reviewed (18 verb-opener flags all pre-existing false positives, none in new articles; 28 curl link failures all known bot-protected, all new links browser-opened live today). Design-editor review: pass - content-only change, new articles follow FINRA/NYDFS, §3.3 incident and GreenLight patterns, no presentation change. Sources reviewed counts distinct sources opened or read in search results across the four domain sweeps plus the RFI and KEV re-checks. |
| 2026-11-30 | 58 | 7 | 1 | 7 added: Chen & Stratton review-bottleneck study + LinearB telemetry (§1.2); McKinsey Global Banking Annual Review 2026 estimated returns (§1.2); FINRA ARTEX alert (§2.5); Wiz ARTEX-Harvester campaign (§2.5); Yang et al. allow-rule elicitation (§2.5); Convex marketplace skill classifier evasion (§3.3); Malspark malicious GGUF models (§3.3). 1 updated: LiteLLM CVE-2026-40217 KEV listing (due 2 Dec 2026). Fed/OCC/FDIC AI RFI re-checked 30 Nov via Federal Register API, still unpublished. CISA KEV latest additions 27 Nov, none AI-relevant in window. REJECTED +8. Glossary +2 (chat template poisoning, GGUF). CI vs EI v1.2: PR acceptance partial D28 (32.7% vs 84.4%). Census 143→150 articles / 39→42 feed / 176→183 rows. Verify 92 passed, 0 failures. |

---

## Link health

Every source link on the site is a live link to the source — verified, not assumed.

- **Last full link audit:** 2026-11-12. All 94 unique URLs then live were verified (86 returned HTTP 200; 7 confirmed in a real browser after automated checks failed on bot protection; 1 truncated URL found and fixed).
- **New links:** every new source link is verified live (HTTP 200 or browser render) before publishing. Truncated or guessed URLs are never published.
- **Current unique URLs:** 366 (includes 7 authoritative reference URLs added for inline prose links on 2026-11-12).

---

## How we vet

The rules the report is built and maintained under. These are not aspirations — they are the working instructions for the daily watch.

- **Information first.** Article headlines lead with the finding, never the source name. The source goes in the parenthetical with the date; the full citation is the Source link at the bottom of the article. This is a knowledge base, not a bibliography.
- **Sources live with the content.** Every article ends with a Source link to its primary source. Subsections that draw on multiple references carry a Sources line. There are no bibliography dumps — a reader verifies each claim at the point where they read it.
- **Inline links.** When prose mentions a source, benchmark, regulation, framework, or product by name, the first mention in each subsection is hyperlinked to its source, so every section is self-contained for a reader who jumps straight to it.
- **Confidence rating.** Every article is rated ●●●● to ●○○○ (see above). When in doubt, the lower level is assigned.
- **Link verification.** Every new link is verified live before publishing (see Link health above).
- **No silent deletion.** When new information supersedes old text, the old text moves to the [archive](archive.html), dated and categorized. The pre-restructure version of the report is preserved in full.
- **The bar for entry.** Something is added or changed only if it could change how a firm building critical systems in finance should act.

---

## Coverage — what we track and what we might be missing

**Covered:** four sections, updated daily — (1) PNL: money, adoption, liability, (2) CIC (Agentic Staff): the agent workforce, (3) Codebase Certification: attesting what is already there, (4) Code Sanitizing Pre-commit: stopping bad code getting in. Focus is critical systems in finance, with the regulatory landscape that governs them (US federal and state, EU, UK, Hong Kong, Singapore, Canada).

**Known gaps — things we are watching for that have not arrived yet:** the live list is on the report's front page, in [What we're watching](index.html#what-were-watching) — the dated events on the horizon and the open questions the report is tracking. It is maintained in the open, in the same file as the report, so it never goes stale.

**How sure are we that we are not missing anything?** Honestly: not certain, and no honest report can claim otherwise. What we can say is that the daily watch runs against the four sections every morning, the review funnel above shows how much is being looked at, and the known-gaps list is maintained in the open. If a reader finds a material development we have missed, that is a defect in the report — the contact address is [ci-sitrep@confluence1.com](mailto:ci-sitrep@confluence1.com).
