# What didn't make it

Every morning we review far more than we publish. Most of what we look at doesn't clear the bar — and until now, what we left out was invisible. This page lists the near-misses: items we considered for the report and decided against, with the reason. Judge for yourself whether we called it right.

Every entry carries one of five reasons — the list is closed:

- **Below the bar** — a single uncorroborated claim, or no methodology disclosed.
- **Already covered** — the report already carries this finding.
- **Superseded** — a stronger source covers the same ground.
- **Out of scope** — not created intelligence in code or finance.
- **Not yet** — plausible, but not verifiable today. These may graduate into the report later.

This list starts 27 November 2026. Earlier decisions weren't recorded — we didn't keep them, so we won't reconstruct them.

If you think we got one wrong, tell us: [ci-sitrep@confluence1.com](mailto:ci-sitrep@confluence1.com).

## The list

Entries appear below as the daily watch makes its calls, newest first.

<!-- ENTRIES: newest first. The daily watch inserts each new entry directly below this line. Format (one line per entry):
- **YYYY-MM-DD — [Title](URL)** (Source). **Reason** — one-line detail.
Reason is exactly one of: Below the bar / Already covered / Superseded / Out of scope / Not yet. -->
- **2026-11-29 — [PathFin.ai Trial Tests How Banks and Payment Providers Verify AI Agents](https://fintechnews.sg/142186/ai/pathfin-ai-agentic-payments-safeguards-mas/)** (Fintech News Singapore). **Below the bar** — controlled-environment proof of concept under MAS SAFR (already in the report); no live accounts, volumes, failure or fraud data, and the bank-held-mandate pattern is already carried by the TrueLayer pilot (27 Nov).
- **2026-11-29 — [WhoDB write-approval bypass via classifier miss (CVE-2026-138032)](https://learnetto.com/ai-resources/mcp-security-cves-november-2026)** (Learnetto, on NVD records). **Below the bar** — niche MCP server, no exploitation shown; the read-only-classifier bypass pattern is already documented (DBHub, 22 Nov).
- **2026-11-29 — [mcp-video-analyzer SSRF to loopback and cloud metadata (CVE-2026-138033)](https://learnetto.com/ai-resources/mcp-security-cves-november-2026)** (Learnetto, on NVD records). **Below the bar** — niche MCP tool, no exploitation shown; unauthenticated/SSRF bridge pattern already documented.
- **2026-11-29 — [AppJet Announces Security Plus Launch and One Million Dollar Audit Pledge](https://businessintelligence.mo/2026/11/27/appjet-announces-security-plus-launch-and-one-million-dollar-audit-pledge/)** (AppJet press release). **Below the bar** — vendor launch with no detection accuracy, false-positive or independent evaluation data.
- **2026-11-29 — [Contral — the AI coding agent that checks its work](https://webmail.hunted.space/dashboard/contral)** (Product Hunt launch). **Below the bar** — vendor launch with no measured catch rate or independent verification.
- **2026-11-29 — [The Day a Scheduled AI Agent Erased 31,000 Lines](https://wpnews.pro/news/the-day-a-scheduled-ai-agent-erased-31000-lines-append-only-discipline-and-first)** (dev.to, via wpnews). **Below the bar** — single unnamed team's anecdote; silent agent damage is already measured in the report (ThinkingBox, Cyera).
- **2026-11-29 — [Wells Fargo Business Terms Make AI Agent Errors the Customer's Risk](https://www.beri.net/article/wells-fargo-online-access-agreement-ai-agents-section-15-business-accounts-no-regulation-e-treasury-ap-agent-revocation-evidence-citi-pnc-citizens)** (Beri). **Already covered** — analysis of the Wells Fargo Section 15 terms already in the report (18 Nov article; effective 24 Nov); no new fact.
- **2026-11-28 — [SAP confirms security incident after suspicious GitHub activity](https://www.bleepingcomputer.com/news/security/sap-confirms-security-incident-after-suspicious-github-activity/)** (BleepingComputer). **Not yet** — SAP confirms suspicious activity and protective measures but not the reported token theft, source-code modification or AI-tool involvement; the CI-relevant claim is uncorroborated.
- **2026-11-28 — [BlackRock takes stock of agentic AI's potential](https://www.thetradenews.com/blackrock-takes-stock-of-agentic-ais-potential/)** (The TRADE). **Below the bar** — Aladdin post-trade exception agent demo with human approval; no adoption, cost, savings or liability figure.
- **2026-11-28 — [Delaware's AI-Run Company Draft: What It Actually Says](https://cellcog.ai/blog/delaware-ai-company-act/)** (CellCog). **Not yet** — commission draft with no bill number, bracketed capital floor and banking expressly excluded; no dated obligation exists.
- **2026-11-28 — [How does AI spend vary across financial institution sizes?](https://fintech.global/2026/11/27/how-does-ai-spend-vary-across-financial-institution-sizes/)** (FinTech Global). **Below the bar** — 27 Nov slice of a September report; forecast spend, global sample with no US breakout, not a new development.
- **2026-11-28 — [Banks Embrace AI but Lag on Governance](https://gfmag.com/technology/1226_an-chart-update-banks-embrace-ai-but-lag-on-governance/)** (Global Finance). **Already covered** — re-reports the SAS / FT Longitude October survey already in the report (22 Nov).
- **2026-11-28 — [UAE Government announces strategic knowledge partnership with MBZUAI](https://www.fahr.gov.ae/en/news/uae-government-announces-strategic-knowledge-partnership-with-mbzuai/?generate_pdf=true&post_id=37212)** (UAE FAHR). **Out of scope** — UAE federal workforce-training programme; no bearing on US investment managers, hedge funds or MGAs beyond hyperscaler partners.
- **2026-11-28 — [AI Gateway Guardrails](https://langfuse.com/changelog/2026-11-27-ai-gateway-guardrails)** (Langfuse). **Below the bar** — vendor changelog feature (block/redact/log) with no detection accuracy, false-positive or latency figures.
- **2026-11-28 — [Microsoft's Agent 365 tackles multicloud AI governance](https://www.infoworld.com/article/4253806/microsofts-agent-365-tackles-multicloud-ai-governance.html)** (InfoWorld). **Already covered** — 27 Nov commentary on the 17 Nov Ignite announcement; no new fact in window.
- **2026-11-28 — [Beyond the prompt: exploring a policy-as-code framework for AI agent governance](https://builder.aws.com/content/3MgFKvG2NXab9c1gXnQrJcLvXA7/beyond-the-prompt-exploring-a-policy-as-code-framework-for-ai-agent-governance)** (AWS Builder). **Below the bar** — explicitly experimental cedar-server prototype, not a production product, no evaluation data.
- **2026-11-28 — [Crypto APIs MCP servers shipped unauthenticated on 0.0.0.0 (CVE-2026-138026)](https://github.com/advisories/GHSA-ch93-chgh-635m)** (GitHub Advisory Database). **Below the bar** — niche MCP servers, no exploitation shown; unauthenticated-bridge pattern already documented (ruflo, 24 Nov).
- **2026-11-28 — [bigcommerce-api-mcp left /sse and /messages unauthenticated (CVE-2026-138034)](https://github.com/advisories/GHSA-wg5w-425h-9fvm)** (GitHub Advisory Database). **Below the bar** — partial-wiring flaw in a niche MCP server, read-only disclosure, no exploitation; pattern already documented.
- **2026-11-28 — [Bagel MCP rsync task used a denylist (CVE-2026-138028)](https://github.com/advisories/GHSA-7xxf-5gcm-m2mv)** (GitHub Advisory Database). **Below the bar** — denylist flaw in a niche MCP pipeline tool, fixed in 2.5.5, no exploitation or finance deployment shown.
- **2026-11-28 — [MLflow AI Gateway permits SSRF through an unvalidated api_base (GHSA-h7x2-h6g9-p789)](https://aibreakingwire.com/security/advisories/mlflow-ai-gateway-permits-ssrf-through-an-unvalidated-api-base-ghsa-h7x2-h6g9-p789)** (AI Breaking Wire). **Superseded** — advisory dated 5 Aug 2026; the 27 Nov hit is an aggregator recrawl, not a new disclosure.
- **2026-11-28 — [Open Code Review: Alibaba's Hybrid LLM Code-Review CLI](https://github.com/alibaba/open-code-review)** (Alibaba). **Below the bar** — no dated release in window; benchmark claims are project-reported with no independent verification.
- **2026-11-28 — [Get the Hook: Purple Hook Stops Flawed AI Code](https://phoenix.security/get-the-hook/)** (Phoenix Security). **Below the bar** — vendor product page with no publication date; headline cost claim is a vendor-modeled comparison with no independent methodology.
- **2026-11-28 — [Agents get metered and sandboxed: GitHub moves Copilot code review to org AI Credits](https://sparkpulse.io/briefs/daily/2026-11-27-agents-get-metered-sandboxed-google-github-set-bill-aws-sets-walls)** (Sparkpulse Daily Brief). **Out of scope** — billing/metering change; says nothing about what the gate catches.
