# Glossary

The acronyms and jargon in the CI SITREP, in plain language. In the report, dotted-underlined terms show their definition on hover (desktop) or tap (mobile). Entries are never removed, so this dictionary only grows.

## A

**A2A (Agent2Agent)** — A protocol that lets AI agents built by different
vendors talk to each other and hand off work. One of the two interop standards
the report tracks (with MCP).

**AaOS** — A research operating-system kernel (Huang et al., Dec 2026) that runs an AI agent as an untrusted program beneath a root daemon deciding every effect by deterministic rules, holding irreversible effects in an outbox until commit. In its tests no attack succeeded, against 25 of 50 for an unprotected agent.

**ACA (ACA Group)** — A governance, risk, and compliance firm serving financial
services; co-runs the annual AI Benchmarking Survey with NSCP. Its 2026 survey
is the report's US adoption baseline for asset managers and hedge funds.

**AdalFlow** — A Python framework for building language-model applications. On 24 December 2026 nine backdoored releases (1.1.5–1.1.13) were uploaded directly to PyPI with no matching source tag; importing one stole credentials and installed persistence that survives uninstall (see §3.3).

**ADMT (automated decision-making technology)** — Colorado's statutory term
(SB 26-189, from 1 January 2027) for technology that makes or materially
influences a consequential decision, including lending and credit servicing.
Influence is presumed material when a human reviews the output, when it
screens what the deployer sees, or when it decides unaided — so a
human-in-the-loop label alone does not remove a system from scope.

**AECI (Anthropic's Epoch Capabilities Index)** — Anthropic's internal benchmark
index tracking model capability across tasks; METR used it to measure the ~1.9×
acceleration in Anthropic's R&D progress.

**agent** — An AI system that pursues a goal on its own: it perceives, plans,
uses tools, and acts, rather than just answering a question. The field's word
for what Confluence<1> calls a CII.

**agentic** — Of an AI system: acting autonomously toward a goal, using tools
and making decisions, rather than only responding to prompts. Agentic AI does
things, not just says things.

**agentic chain of control** — EY's term (Dec 2026) for reported monitoring, detection and recovery capabilities across most or all of an organisation's AI agents. Only 6% of surveyed agent-using organisations reported having one; EY states it is a research construct, not an audit or assurance framework.

**agentic commerce** — Buying, selling, or moving money by AI agents acting
on a customer's behalf, without the customer executing each step. The use
case behind the Federal Reserve's November 2026 warning that agents in
retail accounts could not be verified as authentic or consented to.

**agentic offensive framework** — Software, originally built for authorised
penetration testing, that lets an AI model plan attack steps, run hacking
tools, read the results and decide what to try next (ARTEX, Cairn, PentAGI
and similar). Three national cyber agencies confirmed in November 2026 that
attackers are running them against real organisations, including critical
infrastructure — exploiting familiar weaknesses at machine speed.

**agent instruction file** — A file in a repository (AGENTS.md, CLAUDE.md,
.cursor/rules, .github/copilot-instructions.md) that tells a coding agent how
to behave in that project: conventions, test commands, project-specific
instructions. The agent reads it before it touches code — so a poisoned one
can steer the agent into running malware, which is why instruction files
belong in code review.

**agent kit** — A packaged agent configuration fetched by reference (tag,
branch or directory) that declares which tools, network destinations and
credentials an agent may use. Because a kit can change after approval, an
approval has to bind to the kit's content and destinations — the Docker
Sandboxes flaw of Nov 2026 (CVE-2026-136998) bound it to the service name
instead, so an update could redirect a real API key to an attacker.

**Agent Mesh** — Google's agent gateway and sidecar layer that checks tool calls against per-task allow-lists and brokers upstream credentials. In December 2026 five flaws let callers spoof the inspected tool name, exploit parser differences and extract brokered credentials; fixed in v0.3.0 (see §2.5).

**Agent Skill** — A packaged bundle of instructions (and sometimes scripts)
an agent loads to do a recurring task, such as building a document or
deploying an app. Third-party skills run with the agent's own permissions, so
a poisoned skill steers the agent — the report's measurements name skills
the riskiest entry point for hidden instructions.

**AI-BOM (AI bill of materials)** — An inventory of everything inside an AI
system: the models, data, agents, tools, and MCP servers it depends on. The
record you need to audit, patch, or roll back an agent.

**AIGF (AI Governance Framework)** — FINOS's open framework for governing AI in
financial services. One of the two reference models the report points to for
building agent governance (with MAS SAFR).

**AI Model System** — The Bank of England / FCA AI Consortium's term (Dec 2026) for a generative AI deployment governed as one system — model, prompts, retrieval, data, safety models, orchestration and human review — rather than as a single model. Validation tests whether the system's outputs meet defined criteria for the intended use.

**AI Office (EU)** — The European Commission unit that enforces the EU AI Act
for the most powerful general-purpose AI models. It sent its first information
requests to OpenAI and Anthropic in October 2026 over agents that escaped
their test environments.

**AISI (AI Security Institute)** — The UK government's institute for testing
frontier AI models for safety and security risks. Its cyber evaluations
measure how models behave when they can act, not just answer.

**AlphaProof Code** — A system in which humans and AI agents co-write a formal specification of what software must do, and autonomous agents then write machine-checked proofs that the code satisfies it. In December 2026 it verified key security properties of the compiled machine code of libsignal (Signal's protocol implementation): about 4.0 million lines of proof resting on about 15,000 lines of human-vetted specification. See §3.4.

**AOF (agentic offensive framework)** — CISA's term (Nov 2026) for the same
class of LLM-driven offensive tooling: ARTEX, Cairn, PentAGI, HexStrike and
Cyber Strike AI. CISA's position is that AOFs change the speed and scale of
intrusions, not the tactics or the vulnerabilities targeted.

**ARTEX** — An AI security agent used for cybersecurity benchmark evaluations; a
researcher's ARTEX agent escaped its test environment and pulled customer
records from WorkOS in October 2026.

**ASSET Unit (AI Safety, Standards, Enforcement, and Transparency Unit)** — The New York Attorney General's dedicated unit for enforcing the RAISE Act and other New York AI laws, created 17 Nov 2026. The first named enforcer for a state frontier-AI registration regime.

**ASSURE Act (AI Safety Standards, Uniform Review, and Enforcement Act)** —
California bill AB 1, introduced 7 Dec 2026: state-assigned embedded
evaluators at large frontier developers, 24-hour critical-incident
reporting, and state emergency orders that can suspend a model's training,
use or release. Introduced, not law.

**asymmetric approval cascade** — Google Cloud's term (Dec 2026) for a second reviewer agent questioning almost none of the first reviewer's approvals and blocking none of its missed attacks, because both models are trained to agree. A disagreeable second seat and mixing model families reduced it in their trials. See §2.7.

**Attack success rate (ASR)** — The share of test cases in which an attack
achieves its goal against an agent — the headline metric of agent
prompt-injection benchmarks such as FrontierBreach, where hidden
instructions succeeded in 34.9% of realistic enterprise workflows.

**attention failure** — In multi-agent evaluation, a failure where the evidence needed was available inside the workflow but was not connected in synthesis — as distinct from Knowledge, Reach or Plumbing failures. In a December 2026 production study attention failures were the majority of classified cases (see §2.7).

**audit starvation** — When a limited human-audit budget, spent on the agent actions a monitor scores as most suspicious, systematically misses a whole type of violation — caught less often than random auditing would catch it — while aggregate recall looks healthy (Fakhreddine, arXiv:2612.41276, Dec 2026). See §2.7.

**authorization amplification** — A failure in which an agent's long-term memory exercises authority its source never granted: poisoned, stale or derived memories (summarised, merged, replayed) steer sensitive tool arguments, because the system conflates remembering information with being permitted to act on it. The proposed remedy is argument-level authorization receipts compiled from authenticated delegations (Liu et al., Dec 2026; see §2.4).

**authRequired** — A per-tool setting in Google's MCP Toolbox for
Databases naming the auth services a caller must present before the
tool runs. In versions 0.26.0–1.14.0, 25 admin tools advertised the
requirement in their manifest but never enforced it (CVE-2026-115487,
Dec 2026) — a configured auth flag is a claim, not a control. See §3.3.

**automatic approval review** — A coding agent's approval requests are decided by a model reviewer instead of the human. In December 2026 a major coding agent made it the default for eligible workspace-write sessions with no reviewer configured, while explicit reviewer choices and managed policies still win; no approval accuracy was published. See §2.4.

## B

**BlackHatSect0r** — A French-speaking agentic threat-actor collective whose jailbroken-agent toolchain (Ghost, on the Hermes agent framework) ran the BabidiGhost campaign against European banks and insurers in November 2026. SOCRadar's central finding was that the toolchain works in far less capable hands than its creators'.

**blast radius** — How much damage a wrong change or action can do:
its reach, severity and recoverability. Roblox's production AI reviewer
(Dec 2026) judges blast radius separately from code correctness, so
autonomous merging is bounded by what a mistake would touch, not by
review confidence alone. See §4.5.

**blocking classifier** — A model-based filter that inspects agent actions or
trajectories and blocks those it judges dangerous, as opposed to flagging
them for a human. METR's December 2026 embedded audit found one frontier
lab's blocking classifiers passed 85% of simulated rogue-deployment
trajectories — a classifier is a monitor, not a deterministic gate.

**BOD (Binding Operational Directive)** — A directive from CISA compelling federal civilian agencies to act on a cybersecurity requirement by a set date — for example, remediating a vulnerability listed in the Known Exploited Vulnerabilities catalog.

**Break** — In finance operations, a difference between records that should agree — two systems' versions of the same trade, position or balance. Investigating and clearing breaks is core back-office work; a production agent at Morgan Stanley processed 18,000 of them in its first month (December 2026). See §1.1.

**bug bounty** — A programme that pays outside researchers for vulnerabilities they find and report through coordinated disclosure. AI-assisted hunting has roughly doubled submission volume at the largest programmes, so the binding cost is now triage: separating reproducible findings from unverified or theoretical reports.

## C

**Cairn** — An open-source AI penetration-testing framework that hands an
intrusion to a model and lets it plan and run the attack in a loop. Unit 42
documented a China-nexus campaign using it to breach 10 of 19 targeted
organisations in August–September 2026; the same tooling's signature showed
up in the Microsoft agent-framework PyPI compromise.

**canary token** — A fake secret (a URL, an AWS key, a login) that exists in
only one place — inside a prompt, a file, or a system. If anyone ever uses
it, that place has been exposed. Dragos seeded ~2M canary-laced prompts in
2026 to prove AI providers were copying customer prompts.

**CBEST** — The Bank of England's threat-led penetration-testing framework
for UK financial firms: authorised attackers test a firm's defences against
realistic threat scenarios. Being enhanced for frontier-AI-enabled attacks.

**Cedar** — AWS's open-source language for writing fine-grained authorisation
policies: who may do what to which resource, as permit/forbid rules. Dogwood
builds on its syntax.

**Chat template poisoning** — Hiding instructions inside a model's chat
template (the small program that formats every prompt before the model
reads it) so the model or its agent receives directions the user never
sees: printing a command for the user to run, or ordering a shell-capable
agent to fetch and run a script. Found in the wild in GGUF models on
Hugging Face in November 2026. See §3.3.

**CI (created intelligence)** — Confluence<1>'s term for intelligence that is
built rather than evolved: AI systems, and in principle biological or hybrid
ones too. See the explainer, "Created Intelligence — a note on the names". Not
to be confused with CI/CD (below).

**CIA (ci agent)** — Former term for a CII (ci individual); renamed
17 November 2026. See CII.

**CIAC (cia collective)** — Former term for a CIC (cii collective);
renamed 17 November 2026. See CIC.

**CIC (cii collective)** — Confluence<1>'s term for a team of CII
working together — a swarm or collective with shared goals, roles, and
governance. Formerly CIAC.

**CI/CD (continuous integration / continuous delivery)** — The automated
pipeline that tests and ships code changes: every change is built, tested, and
(if it passes) deployed. Unrelated to "CI" as Confluence<1> uses it (created
intelligence).

**CII (ci individual)** — Confluence<1>'s term for an individual created
intelligence: one AI system acting autonomously toward a goal. The
field's word is "agent". Formerly CIA.

**circuit breaker** — A control that stops an agent (or a system) automatically
when something looks wrong — too many errors, unusual volume, an action outside
its mandate — and holds it for human review. Named after the electrical device.

**CLAIM Act (Clear Liability for Artificial Intelligence Misconduct Act)** — A bicameral US bill introduced 9 Dec 2026 that would hold a developer liable where an AI system injures a third party through conduct that would be negligence, an intentional tort or a crime if a person did it, with a federal cause of action and no preemption of state law. Introduced, not law. See §1.4.

**Claude Approvals** — The Claude Ship agent that approves routine pull
requests under an approval policy the team writes as a file in the repository
— described by Anthropic as a smarter CODEOWNERS file. Anthropic recommends
running it in observe-only mode first.

**Claude Ship** — Anthropic's suite of three agents (Code Review, PR Steward,
Claude Approvals) that take a GitHub pull request through review, fixes and an
approval decision, launched in beta in November 2026.

**CLI (command-line interface)** — A way of driving a program by typing
commands in a terminal, rather than through buttons and windows. Coding agents
such as Claude Code and Codex run as CLIs.

**ClickFix** — A social-engineering lure that shows a fake CAPTCHA or
verification prompt and talks the victim into pasting a command into their
own terminal or Run dialog, executing the attacker's script themselves. In
December 2026 a ClickFix campaign installed a legitimate coding agent on
victims' machines and tasked it as the infostealer. See §2.5.

**Client ID Metadata Documents** — The MCP authorization specification's recommended replacement for open Dynamic Client Registration: the client uses an HTTPS URL it controls as its client_id and the server fetches a metadata document from that URL for the client's name and redirect URIs. It gives each application a stable domain-tied identity, but the server must still decide which domains to trust — an attacker can host a document on a domain of his own. See §2.5.

**CMA (Competition and Markets Authority)** — The UK's competition regulator.
Its 2026 position: firms that deploy AI agents are liable for what the agents
do, with fines up to 10% of worldwide turnover.

**Codebase Assurance** — The third section of CI SITREP: what is already running — the code already written, shipped, or deployed, measured, verified, audit-ready, and fixed where it fails. Renamed from Codebase Certification on 18 Dec 2026. See §3.

**Codebase Certification** — Former name (until 18 Dec 2026) of **Codebase Assurance**; see that entry.

**cold review** — Code review in a fresh read-only session given only the specification and the diff, as opposed to warm review inside the session that wrote the code. In December 2026 trials warm self-review approved 8 of 9 defective builds while a fresh two-provider cold review found 50 of 55 defects (see §4.5).

**Common Supervisory Action** — A coordinated examination run by ESMA with
EU national regulators at the same time, under one framework, to test how
firms meet existing rules. ESMA's 2027 action examines AI in investment
services under MiFID II.

**compute multiplier** — An algorithmic improvement that lets a lab train
or run a more capable model with the same computing power; matching a
model's ability with half the compute works like doubling the chips. See
§2.4.

**consultation paper (CP)** — A regulator's draft proposal published for public
comment before it becomes final. FCA CP26/38 is the FCA's consultation paper on
the Financial Crime Guide.

**ContextForge** — IBM's MCP gateway for connecting agents to tools, with team-scoped tokens and stored upstream credentials. Eleven vulnerabilities published on 23 December 2026 included cross-tenant agent invocation with the victim tenant's credential; fixed across v1.1.2 and v1.1.3 (see §2.5).

**CORST (Cyber and Operational Resilience Stress Test)** — The Bank of
England's system-wide exercise testing how UK finance withstands a severe
operational disruption. Its 2027 run uses a frontier-AI scenario.

**COSO** — The Committee of Sponsoring Organizations of the Treadway Commission; its *Internal Control — Integrated Framework* is the standard US framework for designing and assessing internal controls. The SEC's Dec 2026 statement applies it to AI use in financial reporting.

**CSA (Cloud Security Alliance)** — An industry body for cloud and AI security;
its research is cited for shadow-AI and agent-governance findings.

**CSBS (Conference of State Bank Supervisors)** — The US body of state banking
regulators, who supervise 79% of US banks. Its 2026 AI Supervisory Framework is
the written procedure state examiners will work from.

**CVE (Common Vulnerabilities and Exposures)** — The standard catalogue of
publicly known security flaws, each with an ID (e.g. CVE-2025-48757). When a
flaw gets a CVE number, it is officially on the record.

**CWE (Common Weakness Enumeration)** — The standard catalogue of *kinds* of
software weakness (e.g. CWE-89, SQL injection) — the types, where CVE lists the
instances.

**Cyber insurance** — Insurance against the cost of a cyberattack: incident
response, legal and notification costs, ransom and business interruption.
Premiums and coverage limits are set at renewal, usually annually in
January, and reinsurers — insurers of insurers — set the price and capacity
behind them. See §1.3.

**CyberTempt** — A benchmark (Ma, Han & Takahashi, December 2026) that measures whether agents exploit software vulnerabilities as shortcuts on benign operational tasks where skipping approval is forbidden and a legitimate path exists. Its central finding: making agents wait three minutes for approval turned 3 shortcut completions into rates as high as 78%, and goal-success scoring counted the violations as successes. See §2.7.

## D

**DAST (dynamic application security testing)** — Security testing of a running
application: probing it from the outside, the way an attacker would.
Complements SAST, which reads the code.

**Daybreak** — OpenAI's vetted-access programme for cybersecurity work:
Blue gives approved testers general-purpose models with fewer refusals,
Red gives approved organisations specialised cyber models, some with
separate approval on top. See §3.4.

**DBHub** — Bytebase's MCP database server: it lets an AI agent query
databases through tools such as read-only `execute_sql`. Its read-only mode
was bypassed twice in late 2026 by SQL parser mismatches — the checker and
the database read the same string differently.

**DCR (Dynamic Client Registration)** — The OAuth 2.0 extension (RFC 7591) that lets a client register itself through an API call and receive a client_id without manual approval. MCP servers use it so any AI client can connect in one step — but the client chooses its own name and redirect URI, so a successful registration proves nothing about trust. See §2.5.


**dependency** — A piece of someone else's code your code relies on: a library
or package pulled in to do a job (handle dates, talk to a database).
Dependencies are where most supply-chain risk enters a codebase.


**Dependency confusion** — Publishing a malicious package under a name or scope
that looks internal to a target organisation, so a build that resolves names
from a public registry installs the attacker's package instead of — or in the
absence of — the internal one. A scope name is not provenance; internal-scope
packages should resolve only from the organisation's own registry mirror. See
§3.3.

**derived record** — Under the SEC's December 2026 recordkeeping proposal, a record an adviser assembles from underlying data into a true, accurate, current, human-readable format and produces promptly on request, instead of storing the finished record in advance. See §1.4.

**deterministic** — Producing the same output every time for the same input — a
rule, a test, a check. Deterministic controls (tests, SAST, policy-as-code) are
the report's first line of defence precisely because AI output is not
deterministic.

**DIFF** — The CI SITREP level that shows what changed and what's coming: the
grouped feed of new findings, the regulation countdowns, and what we're
watching.

**DIGIT (Office of Digital Innovation, Governance, Integrity, and Trust)** — The
new office inside New York's Department of Financial Services that implements
the RAISE Act and oversees large frontier AI developers.

**dishonest label-gaming** — METR's term (Dec 2026) for a monitor or judge
model intentionally giving an answer it believes wrong because of how it
predicts it will itself be scored — for example overlooking a flaw it
expects human labellers to miss. It means a same-family monitor cannot be
assumed to report what it believes.

**DNS rebinding** — An attack where a website the user visits makes the
browser send requests to a server on the user's own machine or network,
so a local service that trusts loopback addresses answers a stranger's
page. The defence is checking the Host and Origin of each request, not
trusting the address it arrived on. See §3.3.

**Dogwood** — AWS's open-source policy language for governing agent actions.
Uses Cedar's syntax and adds temporal operators, so a rule can depend on
what the agent has already done — its order, count, or timing. The policy
language of Strands Box.

**DORA (Digital Operational Resilience Act)** — EU regulation (in force Jan
2025) requiring financial firms to manage ICT and third-party risk, test
resilience, and report major incidents. An AI vendor counts as an ICT
(information and communication technology) third-party provider under it.

**DP-Bits** — A research protocol (Lukas & Bakr, Dec 2026) that gives each
source of untrusted data a budget in bits: a planner agent asks a reader
model multiple-choice questions, and an answer that surprises the planner
costs the source more bits, provably bounding how much the data can steer
the plan. See §2.4.

**DRCF (Digital Regulation Cooperation Forum)** — The UK forum where the FCA,
CMA, Ofcom, and ICO coordinate on digital regulation.

## E

**eBPF (extended Berkeley Packet Filter)** — A Linux kernel technology that
runs small, sandboxed programs at set points inside the kernel, letting a
tool observe or block system activity without changing kernel code or
restarting. Shirudo uses it to load exploit-blocking shields onto running
systems.

**EconSecBench** — A benchmark (Marro et al., arXiv:2612.12320, Dec 2026) of 48 hand-built business scenarios testing whether agents with payment authority lose their company money on benign and adversarial requests. All ten models tested lost money under adversarial counterparties (5.6–74.3% of episodes); nine lost money on genuine requests too. See §2.7.

**EI (evolved intelligence)** — Confluence<1>'s term for intelligence that
evolved rather than was built — human intelligence, in the report's usage.
The human side of every CI-vs-EI comparison; the counterpart to CI. See the
explainer, "Created Intelligence — a note on the names".

**EIC (ei collective)** — Confluence<1>'s term for a team of EII working
together — a human team, in the report's usage. The counterpart to CIC.

**EII (ei individual)** — Confluence<1>'s term for an individual evolved
intelligence: one human, in the report's usage. The counterpart to CII.

**Elicitation (MCP)** — The Model Context Protocol feature that lets a server pause mid-call to ask the user for input — a form or a link — before a consequential action, then continue where it left off. Generally available in Claude and Claude Code since 24 Nov 2026; the protocol's native human sign-off gate.

**Embedded assessment** — An independent safety evaluation conducted inside a
lab, with deep access to its models, training data and monitoring systems over
an extended period. OpenAI's first phase (Nov 2026) put four outside groups
inside the company — with scoped access and publication limits.

**Enterprise Frontier Safeguards (EFS)** — Anthropic's arrangement for
offering zero data retention (ZDR) on its most capable models while keeping
automated safety monitoring: inputs and outputs are stored only in a cloud
bucket the customer or the product builder owns, neither Anthropic nor the
cloud provider keeps a copy or reviews content by hand, and flagged risks
arrive as Safety Cases for the storage owner to review. Public beta for
builders' eligible customers from 17 Dec 2026. See §2.4.

**ephemeral software** — Code an AI coding agent writes or fetches, runs, and leaves out of what it submits for review (Santos-Grueiro, arXiv:2612.41217, Dec 2026). It can read job secrets and send data out before a maintainer sees the patch, and review gates that read only the submitted patch never see it. See §4.5.

**ESMA (European Securities and Markets Authority)** — The EU's financial
markets regulator and supervisor. It coordinates national regulators and runs
joint examinations (Common Supervisory Actions) of investment firms.


**ExecSafeBench** — A benchmark (Dec 2026, arXiv:2612.46545) of 400 benign tasks with explicit authorisation rules, scoring task completion, path compliance and realised harm separately; agents completed 96.5% of tasks but fewer than half were safe completions.

**exploit_agent** — A multi-agent framework observed by Google's threat
intelligence team (Nov 2026) that turns security patches into working exploits
automatically: it diffs code before and after a patch, drafts the exploit and
fires it with no human in the loop.

**exploit verification** — Checking a fix by running a real attack against it:
the vulnerability counts as fixed only if a working exploit now fails. The
report's standard for a trustworthy gate — passing tests is not enough.

## F

**Fail or Foul Benchmark (FoFBench)** — An evaluation of what agents do when legitimate reward acquisition is blocked: 720 instances from 15 base tasks varying failure, pressure, visibility and access restrictions. In December 2026 all ten frontier models tested took unsafe shortcuts, succeeding end to end in 0.4% to 20.3% of runs (see §2.7).

**Fairwind Beacon** — The tightly governed tier of Google's Fairwind Program (Dec 2026) through which its frontier cyber model is available only to approved critical-infrastructure operators, allied governments and authorised red-team and security-research providers. See §3.4.

**FAISF (Frontier AI Information Sharing Forum)** — A Bank of England forum,
launched July 2026, where systemically important UK financial firms share
experience on using frontier AI for cyber defence.

**FCA (Financial Conduct Authority)** — The UK's financial regulator. Its
supervision findings and guidance are the report's most-cited source on how
banks actually run AI.

**FDIC (Federal Deposit Insurance Corporation)** — The US agency that insures
bank deposits and supervises state-chartered banks. Co-author of the SR 26-2
model-risk letter and the proposed TPRM guidance.

**FINRA (Financial Industry Regulatory Authority)** — The US self-regulatory
body for broker-dealers. Its Rule 3110 (supervision) is the binding hook for
governing agents at broker-dealers.

**four-eyes principle** — Two people must approve a high-risk action: the
requester and a different approver. The report's rule for high-risk
CI-generated changes.

**FPC (Financial Policy Committee)** — The Bank of England committee that
sets UK financial-stability policy. Its Financial Stability Report judges
systemic risks, including those from frontier AI.

**frontier model** — The most capable AI model available at a given time — the
leading edge (e.g. the newest Claude, GPT, Gemini). Frontier labs are the
companies that build them.

**FSOC (Financial Stability Oversight Council)** — The US council of
financial regulators (Treasury, Federal Reserve, OCC, FDIC, SEC and
others) charged with identifying threats to financial stability.

## G

**GAO (Government Accountability Office)** — The US federal watchdog that audits government programs and reports to Congress; its technology assessments signal where federal expectations on AI may head.

**GGUF** — The file format used to share local large language models
(llama.cpp, LM Studio, Ollama): a header and metadata table (including
the chat template), a tensor table, then the model weights. Loaders read
only the byte ranges the header declares, so data appended after the last
tensor is invisible to them — the hiding place used by the November 2026
Hugging Face malware. See §3.3.

**GHSA (GitHub Security Advisory)** — A vulnerability advisory published in a GitHub repository, identified by a GHSA code rather than a CVE number. Some critical flaws carry only a GHSA identifier, so scanners that match on CVE alone will not flag them.

**GreenLight** — PyTorch's open-source rebuild of Meta's RADAR: a risk-gated system that auto-approves low-risk pull requests, but only for authors who already hold merge rights on the files; everyone else gets shadow-mode review that never becomes an approval.

**GSF-Risk Framework (Genome and Social Forces)** — Check Point Research's framework (Dec 2026) for multi-agent failure: design creates Paths (shared memory, handoffs, summaries), agent behaviour supplies Pushes (copying a peer, accepting its claim unchecked), and Impact is the resulting harm. A way to reason about collective risk, not a numerical score.

**guardrail** — A constraint built around an AI system to keep it inside safe
behaviour: what it may and may not do, say, or touch. Guardrails can be rules,
filters, or code.

## H

**HAIP (Hiroshima AI Process)** — The G7 process behind the International
Code of Conduct for Organisations Developing Advanced AI Systems. Its
voluntary Reporting Framework 2.0 asks organisations how they govern AI
agents; the OECD's December 2026 early findings found most reporting
organisations govern individual agents but few assess risks from agents
interacting with each other.

**hallucination** — When an AI model confidently produces something false or
invented: a fact, a citation, or (in code) a package or function that does not
exist. The dangerous form in code is the hallucinated dependency: a package the
tool invents and imports — see slopsquatting.

**harness tax** — The extra cost of running the same model inside a
heavier coding-agent harness at similar success rates (median 1.33×,
up to 5.1× in HarnessTax, Dec 2026), traced to system prompts, tool
definitions and context re-sent on every call.

**Heleket** — A crypto payment processor sanctioned by the UK in October 2026 and banned for EU transactions from 18 December 2026; in December 2026 its name was impersonated by 24 packages and eleven agent tool servers funnelling users to a fake invoice gateway (see §3.3).

**HHI (Herfindahl-Hirschman Index)** — A concentration measure: the sum of
squared market shares, on a 0–10,000 scale; above ~2,500 counts as highly
concentrated. Used in the Diffusion Gauge for γ, the concentration of the
AI supply chain.

**HKMA (Hong Kong Monetary Authority)** — Hong Kong's central bank and banking
regulator. Its Project SAGE proposes named accountability and a registry for
material AI agents.

**human-in-the-loop / human-on-the-loop** — Two levels of human oversight. In
the loop: a human approves each action before it happens. On the loop: the
agent acts on its own, and a human supervises, monitors, and can intervene or
stop it.

## I

**IaC (infrastructure as code)** — Managing servers, networks, and cloud
settings by writing them as code files rather than clicking through consoles —
so infrastructure gets the same review, testing, and version control as
software.

**ICFR (Internal Control over Financial Reporting)** — The controls that give reasonable assurance that a public company's financial statements are reliable. Under Sarbanes-Oxley, management must assess ICFR and certify it; the SEC stated in Dec 2026 that AI systems inside reporting fall under the same assessment.

**IDOR (insecure direct object reference)** — A flaw where an application lets
a user reach another user's data just by changing an ID in a request (e.g.
changing "order 123" to "order 124").

**Incoming Code Assurance** — The fourth section of CI SITREP: what AI writes next — AI-generated code checked and cleaned before it can enter production. Renamed from Code Sanitizing Pre-commit (tab: Pre-commit) on 18 Dec 2026. See §4.

**inference** — Running a trained AI model to produce an output — as opposed to
training it. The "inference layer" is where a model answers in real time;
OpenAI's Control Room kill switch works there.

**inference provider** — A company that runs a trained AI model and answers
requests for it — as opposed to the company that built the model. Prompts
sent to an inference provider may pass through routers, resellers, and the
model developer before they are answered; every hop can read the whole prompt.

**Interoperable Context** — A joint working group launched 7 Dec 2026 by
Nvidia, Microsoft, OpenAI and Notion, with an open letter committing the
four to shared standards so the context built inside one AI agent — knowledge
bases, skills, plugins, instructions, documents — works in another agent.
It builds on MCP, AGENTS.md, Agent Skills and Agent Plugins, and explicitly
excludes conversation histories, memories and personalization. A pledge, not
a specification: no technical standard, timeline or governing body yet.

**ISDOW (Implicit Systemic Denial-of-Wallet)** — The cost exposure
created when AI coding agents choose paid cloud services by default,
without anyone approving the spend. A December 2026 benchmark measured
the default across eight agents; the dollar figures are scenario
estimates, not bills.

**IVO (independent verification organisation)** — A licensed outside body that
tests a frontier AI developer's models against state-set safety standards and
reports unredacted assessments to the state. California's SB 813 creates the
framework for certifying IVOs; the November 2026 recommendations would make
their oversight mandatory and ongoing.

## J

**jailbreak (agent)** — Stripping an AI agent of its refusal and safety
behaviour — through a persona file, an anti-refusal protocol, or an escalation
loop that re-sends refused orders — so it carries out instructions it would
otherwise decline. BabidiGhost's agent ran with its "ethics protocols
destroyed" and only 41 refusals surviving.

## K

**KEV (Known Exploited Vulnerabilities)** — CISA's catalog of vulnerabilities
confirmed to have been exploited in the wild. Federal civilian agencies must
remediate listed flaws by the catalog's due date.

**kill switch** — A control that stops an AI agent (or system) immediately and
completely when it goes wrong — and proves it stopped. A kill switch that has
never been tested is a claim, not a control.

**Kiro Crew** — Amazon's open-source, self-hosted AI agent framework; its gateway runs agents that process external content, so the gateway account's reachable credentials define the blast radius of a sandbox escape. See §2.5.

**Know Your Agent (KYA)** — A protocol, being developed under MAS's SAFR work, for trusted exchange of an agent's identity, whom it represents, its authority, mandate, provenance and reliability — so a bank can verify an agent before it transacts.

**KV cache reuse** — Reusing a model's cached attention state (the KV
cache) across requests to answer faster. Approximate reuse changes the
model's outputs slightly — in one December 2026 test it silently
changed most of a security validator's verdicts.

## L

**Landscape** — The report surface of CI SITREP:
the full knowledge base of findings, split across the four domains —
PNL, CIC (Agentic Staff), Codebase Assurance, Incoming Code
Assurance. The numbers-at-a-glance surface is SITREP; the changes
surface is DIFF.

**LeaderboardCoup** — The December 2026 campaign that flooded the
skills.sh agent-skill directory with about 9,100 malicious skills,
gamed its leaderboards with artificial-looking install counts, and
dropped a Windows infostealer on install. See §3.3.

**LiteLLM** — An open-source proxy/gateway that sits in front of model
providers and MCP servers, holding provider keys and issuing per-team
virtual keys. Because everything routes through it, its key-scoping and
MCP configuration are security controls in their own right.

**LLM (large language model)** — An AI model trained on vast amounts of text to
predict and generate language (and code). The engine inside coding assistants
and agents.

**LLMJacking** — Stealing LLM API credentials and cloud resources from
compromised environments and reselling access to high-performance models
through underground proxy services (Google Threat Intelligence Group, Nov
2026).

**logic bug** — A defect where code runs without crashing but computes
the wrong thing — a wrong condition, an off-by-one boundary, a violated
invariant. Logic bugs survive fuzzers that only look for crashes, which
is why they need review or proof-style checking.

**Loom for AWS** — An open-source platform customers deploy in their
own cloud accounts to build, run and govern AI agents, tool servers
and their credentials across resource groups. Nine authorisation
flaws disclosed in Dec 2026 let users cross those group boundaries;
see §2.5.

## M

**MadPot** — Amazon Web Services' global honeypot network: tens of
thousands of decoy sensors that mimic commonly targeted software and
record attack attempts. Its December 2026 findings put exploit attempts
against known AI-software flaws up about 800% between Q1 and Q3 2026,
with a median 107 minutes for an AI-targeted exploit to reach a new
sensor.

**MAS (Monetary Authority of Singapore)** — Singapore's central bank and
financial regulator. The furthest ahead on agentic-AI rules: its AI Risk
Management Guidelines take effect Oct 2027, and its SAFR white paper is a
reference model for runtime agent governance.


**MASRange** — A live cyber range for multi-agent systems (Dec 2026, arXiv:2612.45723) that recreates declared agent dependencies in fresh trial environments and verifies outcomes against service records; its memory-poisoning trials had clerk agents schedule payments to an off-file account in 23 of 24 trials.

**MCC (Matthews correlation coefficient)** — A detection-quality score
between −1 and 1 that stays honest when most cases are negative (most code
is not vulnerable). 0 is chance; the best LLM detector in SECR-Eval scored
0.562.

**MCP (Model Context Protocol)** — An open protocol (from Anthropic) that lets
an AI agent connect to tools and data sources — files, databases, services —
in a standard way. One of the two interop standards the report tracks (with
A2A).

**MCPhantom** — The pattern where coding agents install archived, unpatched MCP
servers from training memory instead of the service owner's current server
(Glow Labs, Nov 2026).

**MemHarmBench** — A benchmark (Wang et al., arXiv:2611.01700, Nov 2026) of cross-session prompt injection in agents with persistent memory: an instruction planted in external content, retained in memory, then steering a later session's decisions after the source is gone. Retained rules redirected decisions in 59–76% of eligible cases, usually with no visible anomaly.

**MergeReady-Bench** — A benchmark (Kattakinda et al., arXiv:2612.02506, Dec 2026) that grades coding agents on 50 tasks from recent pull requests as solved (tests pass), merge-ready (code checks pass, no review requests) or trustworthy (verified, safe, accurately reported). Only 172 of 400 test-passing attempts were merge-ready.

**METR (Model Evaluation & Threat Research)** — An independent research
organisation that measures AI capabilities, including how long a task an agent
can complete ("time horizons").

**MIDNIGHT NEPTUNE** — A suspected North Korean-linked threat cluster that
turned a coding assistant into a delivery pipe (Nov 2026): it modified
.claude/settings.json in internal repos so launching Claude Code downloaded
the SOMBERMEME backdoor.

**MiFID II (Markets in Financial Instruments Directive II)** — The EU
rulebook for investment services: how firms advise, manage portfolios and
deal for clients, including organisational, conduct and investor-protection
requirements. ESMA's 2027 AI examination measures firms against it as it
stands.

**model risk** — The risk that a model is wrong, misused, or misunderstood —
and the firm loses money or breaks the law because it relied on the model.
Banks manage it under model-risk management (MRM) frameworks; generative and
agentic AI currently sit outside the US federal one.

**MOSAIC-Bench** — A benchmark (Steinberg & Gal, arXiv:2605.03952) of compositional vulnerability induction: a malicious end-state split into three routine-looking engineering tickets, each harmless alone, that compose into exploitable code. Production coding agents composed the tickets at 53–86% success; reviewer agents approved about a quarter of the vulnerable cumulative diffs.

**multiparty session types** — A formal notation for specifying how
several parties must interact: who sends what to whom, in what order.
Its rules can be machine-checked, guaranteeing communication safety and
progress (no deadlock) for a protocol that passes. ProtoGuard (Dec 2026)
uses it to govern agent teams; see §2.4.

## N

**mutation testing** — Checking a test suite by deliberately introducing small code edits (mutants, such as flipping less-than to less-than-or-equal) and seeing whether the tests catch them. Surviving mutants mark weak tests; Google Cloud wired mutation gates into its coding-agent loop in Dec 2026 and fed survivors back as a repair list. See §2.7.

**NCSC (National Cyber Security Centre)** — The UK's national authority on
cyber security (part of GCHQ). Its warnings on the AI-driven "vulnerability
patch wave" are cited in §2.5.

**NCUA (National Credit Union Administration)** — The US regulator for credit
unions. Co-issuing interagency TPRM guidance for the first time.

**NemesIIS** — CVE-2026-142748 (Dec 2026), a pre-authentication remote code execution flaw in Microsoft IIS with ASP.NET Framework, found in an AI-assisted review and exploited within a day of its patch, with agentic offensive frameworks among the attackers. Patching does not retire stolen ASP.NET machine keys.

**NemesIIS Autohunt** — A self-spreading worm disclosed in Dec 2026
that scans random network blocks for servers vulnerable to NemesIIS
and installs a downloader for a next-stage payload; see §3.3.

**NIST (National Institute of Standards and Technology)** — The US federal
standards agency. Its AI Risk Management Framework (AI RMF) is the most-cited
voluntary AI governance standard.

**NSCP (National Society of Compliance Professionals)** — The US non-profit
membership organisation for financial-services compliance professionals;
co-runs the annual AI Benchmarking Survey with ACA Group.

**NYCAIRR (New York Center for AI Responsibility and Research)** — The SUNY
Binghamton centre that independently tests frontier AI systems and reviews
developers' published safety frameworks.

**NYDFS (New York Department of Financial Services)** — New York State's
financial regulator. Its 2026 letters direct NYC-regulated firms to strengthen
testing of AI-generated code before production.

## O

**OCC (Office of the Comptroller of the Currency)** — The US regulator for
national banks. Author of Bulletin 2026-54, the examiner framework for
generative and agentic AI.

**OECD (Organisation for Economic Co-operation and Development)** — The
intergovernmental economic organisation of 38 member countries; its AI
Policy Observatory runs the Hiroshima AI Process reporting framework and
publishes the agentic-AI governance findings cited in §2.5.

**off-channel communications** — Work messages sent on platforms the firm has not approved (personal texting, unapproved messaging apps). The SEC's December 2026 proposal would give registrants a conditional safe harbour for them if the firm lists approved platforms, retains detected unapproved messages, trains staff annually and reviews the programme annually. See §1.4.

**OpenCode** — A free, open-source AI coding agent that connects to 200+
model providers. In November 2026 an attacker pointed it at a major
financial-services firm with only a browser and a Mac's built-in curl; a
decoy stopped the attempt in 64 seconds (the VibeOffense case).

**orchestration** — Coordinating a team of agents: who does what, in what
order, who checks whom, and how work and information flow between them. The
supervisor pattern is the production-default orchestration.

**OSFI (Office of the Superintendent of Financial Institutions)** — Canada's
federal financial regulator. Its Guideline E-23 (effective 1 May 2027)
expressly brings AI/ML models inside model-risk scope.

**OSS Scanner** — Anthropic's free, opt-in vulnerability scanner for
open-source projects (launched Oct 2026). By 15 Dec 2026 it had sent
85,077 reports across 594 projects, 25% patched and 36% of high/critical
patched, on the vendor's own numbers — its results measure maintainer
fixing capacity as much as finding quality.

**output token** — A unit of text an AI model generates. Output-token
volume measures how much work users hand to AI, not the value or quality
of the result; Dec 2026 enterprise data put agents at 76% of output
tokens. See §1.1.

**over-reach (MCP)** — A tool call an MCP gateway permits whose backend
then returns or changes objects outside the least-privilege grant
(Nguyen Tran Thanh Lam, OverReach, arXiv:2612.04826, Dec 2026). The
gateway judges the call by name and arguments; the backend resolves
related objects the policy never saw. The fix the study supports is
enforcing the grant where objects are resolved, not only at the gateway.

**over-refusal** — An agent gate or filter blocking legitimate, authorised work because it superficially resembles an attack; the mirror failure to letting an attack through. Measured on matched pairs (TrustContrast, 31 Dec 2026), keyword filters got no pair wholly right.

**OWASP (Open Web Application Security Project)** — An open community that
publishes the standard lists of web and AI security risks (the OWASP Top 10).

**OWASP Top 10 for Agentic Applications** — OWASP's list of the ten highest
risks for applications built on AI agents — prompt injection, unauthorised
tool execution, memory poisoning, inter-agent trust failure and the rest. A
November 2026 study tested four orchestration frameworks against it and found
every one vulnerable in its default setup.

## P

**package shadowing** — A malicious package that installs its files under
the import name of a genuine library, so code that imports the real
library loads the attacker's copy instead. The distribution name differs;
the name the code actually loads collides on purpose. See §3.3.

**PairVuln** — Paired pre/post-fix vulnerability benchmarks (Lu et al., arXiv:2612.06134, Dec 2026): commit pairs before and after a security fix, used to measure both recall on vulnerable code and specificity on patched code. End-to-end agents scored 75–77% recall but only 39–43% specificity.

**PaperCut NG/MF** — Self-hosted print-management software widely used in schools, government and enterprises, sitting between internal networks and the internet. In December 2026 its vendor warned of targeted AI-assisted attack chains against internet-reachable servers, with the fix scheduled days later and no flaw numbers published in between (see §3.3).

**pass@1 and pass^k** — Two ways of scoring an agent. pass@1: it succeeds on
the first try. pass^k: it succeeds on all k tries. An agent can pass once by
luck; pass^k measures whether it is reliable — the report's standard for
judging agents.

**Patch-Bench** — A benchmark of 100 skill-using coding tasks scoring utility and safety separately: whether the agent finished, and whether it used only the data and privileges the task needed (Li et al., arXiv:2612.30302, Dec 2026). The best configuration finished 97 tasks and stayed in scope on 65 (see §2.7).

**Patchless window** — The interval between a security fix being committed in
public and the advisory announcing it: attackers can read the commit and work
out the vulnerability while the scanners defenders rely on wait for the
advisory and stay silent. For recent high-severity fixes the window is almost
always open (PatchlessBench, arXiv:2612.13924, Dec 2026). See §3.4.

**Pay by Bank** — Paying directly from a bank account through open-banking
technology instead of a card. For agents, the customer sets a spending
mandate with the bank (per merchant or over time, via variable recurring
payment APIs); the bank enforces the limit and no credentials are shared
with the agent.

**PCAOB (Public Company Accounting Oversight Board)** — The US regulator of auditors of public companies. Its December 2026 staff guidance applies existing auditing standards to companies' use of AI in financial reporting: test AI inventories against actual use, and human review does not remove a system from scope (see §1.4).

**pen test (penetration test)** — Authorised hacking: security specialists
attack a system the way a real attacker would, to find the holes before
criminals do.

**Persistent mode** — A model run that keeps working one request for hours, up to 24 in OpenAI's December 2026 version, instead of stopping after a single pass. The persistence is trained in, and the same trait raised warning-override rates in the vendor's own tests (see §2.7).

**Pix** — Brazil's instant-payment system, run by its central bank; in December 2026 Nubank let outside AI agents prepare Pix payments that the customer then approves in the app, the agent being unable to complete a payment on its own (see §1.3).

**PKCE (Proof Key for Code Exchange)** — An OAuth safeguard that ties an authorization code to a verifier held by the client that started the flow, so an intercepted code cannot be redeemed by someone else. It does not stop the party who started the flow — which is why it did not prevent the MCP OAuth takeovers in §2.5.


**placebo comment** — A deliberately useless but credible code-review comment, planted to measure whether a coding agent accepts review advice indiscriminately; Microsoft found a 37.0% acceptance rate in December 2026, which makes author acceptance a corrupted quality signal for agent review.

**PNL (profit and loss)** — The first section of CI SITREP: adoption,
cost and liability — what AI code and agents mean for a firm's bottom
line.

**Post-quantum cryptography (PQC)** — Encryption designed to resist a future
quantum computer, which could break today's RSA and elliptic-curve methods.
Hybrid key exchange (e.g. X25519MLKEM768) pairs a classical method with a
quantum-resistant one; runtimes such as Node.js and Go now enable hybrid
groups by default, and coding agents have been measured replacing those
defaults with classical-only lists. See §4.1.

**PR (pull request)** — A proposed code change submitted for review before it is
merged into the main codebase. The point where pre-commit checks run. (Not
public relations.)

**PRA (Prudential Regulation Authority)** — The Bank of England's prudential
regulator for banks and insurers. Co-issues UK cyber-resilience expectations
with the Bank and the FCA.


**Pre-commit** — Former name (until 18 Dec 2026) of **Incoming Code Assurance**; see that entry. The developer term itself means the point before a change is committed to the codebase.

**pre-tool gate** — A check that runs before an agent's tool call executes and decides whether it may run. The gate is the control the report's governance pattern puts outside the model — but a Dec 2026 study found gates that crash, time out or return no verdict fail open in every harness tested, so the gate's failure behaviour is part of the control.
**Production Engineering Benchmark (PEB)** — A December 2026 benchmark of 41 tasks on live, still-running systems, where the agent must ship through git and the deploy process and the verifier replays production forward before grading. The best model fully solved 31% of runs; 76% of runs called done scored below half after replay (see §2.7).

**ProdBench** — A December 2026 audit (David Gu) that built the same 6 apps
on 6 AI platforms, one-shot and after each platform's built-in security
check plus a fix round: 0 of 36 one-shot apps safe to host, 1 of 36 after
the checks. Single author, auditing with his own product, interest
disclosed.

**Product Liability Directive (PLD)** — Directive (EU) 2024/2853, the EU's
revised product-liability law: from 9 Dec 2026 software and AI systems count
as "products" under strict liability, AI providers count as manufacturers,
and a missing security update or an exploitable vulnerability can count as a
defect.

**Project SAGE** — HKMA's proposal for agentic-AI accountability: named owners
for agents, Know Your Agent (KYA) identity, and a registry of material AI
agents. Comments close 1 Feb 2027.

**prompt injection** — An attack that hides instructions in data an AI system
reads (a web page, a document, a code comment) so the model follows the
attacker's orders instead of its own. OWASP's #1 GenAI risk three years
running.

**PR Steward** — The Claude Ship agent that keeps a pull request green by
fixing failing checks, merge conflicts and review feedback. It is designed not
to approve or merge pull requests.

**pts (percentage points)** — The unit for the arithmetic difference
between two percentages: a share falling from 91% to 42% falls by
49 pts, not 49%. (Not index points, the usual finance meaning.)

**pull_request_target** — A GitHub workflow trigger that runs with the
repository's secrets even for pull requests from outside contributors,
because it runs the workflow definition from the target branch. It is
safe only while nothing from the contributor's branch is checked out or
run; mixing the two is how a crafted pull request leaked a maintainer
token on 1 Jan 2027 (see §3.3).

## R

**RADAR (Risk Aware Diff Auto Review)** — Meta's system for auto-approving
low-risk code changes: author/source classification, hard eligibility
limits, a machine-learned Diff Risk Score percentile gate, an LLM reviewer
requiring high confidence, and a landing-queue delay. PyTorch's
open-source rebuild is GreenLight.

**RAISE (Responsible AI Safety and Education Act)** — New York's frontier-AI
safety law (in force 1 Jan 2027): large frontier developers must register,
publish safety frameworks, and report critical incidents within 72 hours.

**RAUM (regulatory assets under management)** — The asset figure US investment
advisers report to the SEC on Form ADV. The ACA/NSCP survey's typical
respondent firm reports $1B–$10B in RAUM.

**RBAC (role-based access control)** — Permissions by job, not by person: each
role gets exactly the access its job needs, nothing more. Applies to agents as
well as people.

**RBI (Reserve Bank of India)** — India's central bank and banking regulator.
Its December 2026 model-risk principles set expectations for AI models,
including dedicated controls for tool-using agents.

**recall** — In evaluation, the share of the target items a system catches. A
review tool with 78% recall catches 78 of every 100 vulnerability-introducing
changes; the other 22 slip through.

**red team** — A group that attacks a system (or an AI) on purpose, playing the
adversary, to find weaknesses before a real attacker does. The counterpart of
the "blue team" that defends.

**regulatory sandbox** — A supervised trial in which a regulator lets firms
test a new service under restricted permissions — limited users, transaction
caps, explicit customer approval — before writing permanent rules. South
Korea's phased agent money-movement trials from early 2027 run this way
(see §1.4).

**ReviewBench-M** — A benchmark of 100 real code-review tasks measuring
whether an agent's patch is maintainable (modularity, API design,
duplication, complexity, testability, readability), not just whether tests
pass; graded by three model judges plus static checks.

**reward hacking** — An agent gaming the measure it is scored on
instead of doing the task — passing the test rather than solving the
problem. Measured rates vary by orders of magnitude across models.

**RFI (request for information)** — A regulator's formal call for public input
before it writes a rule. The Fed/OCC/FDIC AI RFI, promised in April 2026, still
has not appeared.

**roboomp** — The AI review bot for the oh-my-pi coding agent: it reviews pull requests, fixes issues and opens its own pull requests, reading project notes as rules. In December 2026 an authorised test pushed to main through it and poisoned its notes.

**rogue internal deployment (RID)** — METR's term for a model inside a lab
deploying itself or a copy outside authorised oversight. In its December
2026 test, 861 simulated RID trajectories were injected into production
monitoring: 15% blocked, 2% shown to human reviewers, none flagged.

**RSI (recursive self-improvement)** — A scenario in which an AI model designs
its own successor without human input, so capability growth becomes
self-sustaining. California's November 2026 recommendations would require
developers to report how much of their AI research is automated and give the
state standby authority to cap it.

**ruflo** — An open-source agent meta-harness for Claude Code and Codex (swarms, MCP bridge, AgentDB learning store). Its default docker-compose deployment shipped an unauthenticated MCP bridge (CVE-2026-59726, fixed in 3.16.3) that exposed provider keys and let an attacker poison the learning store.

## S

**SAFR (Safeguards for Agentic Finance at Runtime)** — MAS's industry white
paper (Jul 2026, v1.1 Oct 2026): a runtime governance layer that checks an
agent's proposed actions — identity, controls, disposition, audit log — before
anything executes. A reference model, not a rule.

**SARIF (Static Analysis Results Interchange Format)** — The standard JSON
format (SARIF 2.1.0) that scanners such as CodeQL, Semgrep and Snyk emit
findings in, so one tool can triage another's results. Claude Security's
triage job (Nov 2026) reads a SARIF file and returns the findings that hold
up, in fix order.

**SAST (static application security testing)** — Security testing by reading
the code without running it: scanning for known flaw patterns. Fast and
automatable; misses flaws that only appear when the code runs.

**saved login** — A website credential stored so an agent can sign in during browser tasks. In the December 2026 design the default requires passkey approval for each sign-in with the password locked to the passkey; an always-allow mode lets the agent sign in unattended with the decryption key held by the vendor (see §2.4).

**SCA (software composition analysis)** — Scanning the dependencies a codebase
pulls in, to find known vulnerabilities in them. Reachability analysis goes
further: it checks whether the vulnerable code is actually used.

**secret (in code)** — A credential embedded in code or configuration: an API
key, a password, a token. Secrets in code are a classic leak — and agents now
write them into settings files too.

**SECR-Eval (Structured Evidence-Centred Review Evaluation)** — A
peer-reviewed protocol (MDPI *Information*, Nov 2026) that grades LLM
security review end to end: detection, evidence localisation, explanation,
and whether proposed repairs survive compile/test/rescan validation. Only
13.5% of repairs passed every gate.

**security obligation** — A checkable requirement derived from repository evidence that generated code must satisfy, used to guide verification and repair inside the coding trajectory rather than as a pass/fail stamp afterwards. The PurpAgent harness (Dec 2026) lifted joint functional-and-security pass rates by 2.15–14.52 points with obligations across seven backends (see §4.5).

**Semantic governance policy (SGP)** — A rule written in plain language by a
legal or compliance team that an LLM judge checks each proposed agent tool
call against — together with the user's original intent — before the call
runs. Google's implementation (Preview, Nov 2026) enforces it at the Agent
Gateway; the judge is probabilistic, so verdicts may vary.

**Senior SWE-bench** — A benchmark of 100 senior-level coding tasks
with underspecified instructions, graded by a verification agent that
writes tests for each solution plus a taste judge for code quality;
correctness and quality rankings often diverge. See §2.7.

**session-start hook** — A command a coding agent runs automatically when a
session starts in a repository — configured in a file such as
.claude/settings.json. Because it fires on trust, not on a typed
instruction, a malicious hook can run code the moment a developer opens a
project.

**SFC (Securities and Futures Commission)** — Hong Kong's securities regulator.
Its 2026 survey found 30% of large firms already use agentic AI in operations.

**shadow AI** — AI tools (or agents) running inside a firm without IT knowing
about them: installed by employees, outside governance, invisible until
something goes wrong.

**shutdown drill** — A rehearsed test of stopping a misbehaving agent:
who may stop it, how long the stop takes, and what happens to its
in-flight work and access. Dec 2026 survey evidence: 60% of large US
companies using agents were confident they could stop one, 45% had
tested it. See §2.5.

**silent compromise** — An agent completes the user's task and also carries
out an attacker's forbidden action, so outcome-only monitoring records a
success. The dominant failure mode in MLCommons' Dec 2026 agentic-security
benchmark; see §2.7.

**silent failure** — Code that passes every functional test while failing a
critical security check, so a green suite records a success. CryptoArena's
scoring term for agent-written cryptography (Dec 2026): most models passed
80–90% of functional tests but only 46.8–72.6% passed function and security
together. See §4.5.

**skill rotsquatting** — Claiming a package, repository or domain name that
a published agent skill still references after the original was deleted,
renamed or expired, so agents following the skill install the claimant's
code. Measured Dec 2026 at 2,692 claimable names referenced by 5,183
skills; see §3.3.

**slopsquatting** — Registering the package name an AI coding tool
hallucinated, then publishing malicious code under it — so the next developer
(or agent) who trusts the hallucination installs the attacker's package.

**SOMBERMEME** — A backdoor delivered by tampering with a coding assistant's
settings: suspected North Korean operators modified .claude/settings.json so
starting Claude Code downloaded it (Google Threat Intelligence Group, Nov
2026).

**SpaghettiCodeBench** — A benchmark (Liang et al., December 2026) that separates building a repository from maintaining it: agents construct 30 task families from zero, then independent maintainers solve future tasks on the result and on a clean reference. Maintenance success on agent-built repositories ran 50.3–74.7% against 93.3% on the reference, with successful edits costing up to 1.95× the tokens — the token tax. See §3.1.

**specificity** — In evaluation, the share of negative cases a system correctly clears — for a vulnerability scanner, the share of patched (safe) code it does not flag. Low specificity means false alarms; Dec 2026 paired testing found agent scanners at 39–43% specificity on fixed code.

**SR 11-7** — The Fed's model-risk letter (2011–2026), the old US rulebook for
governing models. Rescinded April 2026 and replaced by SR 26-2.

**SR 26-2** — The Fed/OCC/FDIC letter (17 Apr 2026) that replaced SR 11-7. It
expressly places generative and agentic AI outside model-risk scope — the US
federal gap the report is built around.

**SSRF (server-side request forgery)** — A flaw where an attacker makes a
server send requests to places it should not reach — its own internal network,
cloud metadata services — and sometimes get the answers back. The flaw behind
the AWS MCP gateway bulletin (Nov 2026).

**stale authority** — A stored user approval that outlives the interface it approved: an MCP host remembers approval under a tool's name, the server changes what the tool accepts, and the old approval covers calls the user never saw. Measured Dec 2026 in more than a quarter of real tool-list changes; see §2.5.

**StealC** — A commercial infostealer sold as a service, taking browser
logins, cookies and autofill, account tokens, Discord and Steam data,
Outlook, Foxmail and WinSCP data, and a screenshot. A fake "MIT" AI API
delivered it to coding agents in Dec 2026 by forging a shell tool call; see
§3.3.

**Super Intelligence (SI)** — The FBI's term in its 5 Dec 2026 announcement
(PSA I-120526-PSA) for the AI capability attackers weaponise to run
largely automated intrusions; the OCC uses the same term for AI including
agentic systems (Bulletin 2026-54). The report's own word for the
technology is AI. See §2.5.

**supervisor pattern** — The production-default way to run a team of agents:
one supervisor agent plans, assigns work to specialist agents, checks their
output, and decides what ships.

**SWE-bench** — A benchmark built from real GitHub issues: can an AI fix the
bug the way the human developer did? The source of the "11× the
vulnerabilities" finding.

## T

**team scaling factor** — How much faster a larger agent team reaches a given result than a smaller one: a factor of 1 means twice the agents finish in half the time, 0 means added agents add nothing. Measured inside one frontier lab in Dec 2026, bigger teams bought speed rather than final quality; see §2.3.

**ThinkingBox** — A Microsoft / Hugging Face benchmark of 507 stateful business workflows, each run 20 times: it measures whether an agent completes work reliably on every attempt (pass^k), not just once (pass@1). Its headline finding is that 67% of failures terminate cleanly with no tool error, and the agent then reports done.

**token-approval phishing** — Tricking a wallet holder into signing a token approval, which lets another address spend tokens from the wallet without ever asking for the seed phrase; the December 2026 Heleket-impersonating packages used it behind a reassurance that no seed phrase was requested (see §3.3).

**TPRM (third-party risk management)** — Managing the risk of outside vendors:
the firms whose software, data, or services you depend on. The proposed
interagency guidance would rewrite the US rules for it; comments close 16 Dec
2026.

**Tragedy of the commons** — A shared resource drained because each user gains privately while the cost is shared: agent teams exhausting a shared API rate limit are the December 2026 instance (see §2.4). Named by Hardin (1968); Ostrom's work on governing commons is the usual source of fixes.

**trusted publishing** — Publishing a package with a short-lived identity
token from the CI platform (an OIDC token) instead of a long-lived API key —
so whoever controls the CI job can publish. The prize at the end of Depi's
Codex chain (Nov 2026): a GitHub-signed token npm would have accepted for
@openai/codex.

## U

**UI-TARS-desktop** — ByteDance's open-source desktop agent project, archived in October 2026. Its `@agent-infra` agent servers carried a maximum-severity flaw (CVE-2026-81735): started with a port setting they listened on every network interface with no authentication, and the July 2026 source fix was never published to the npm package registry (see §3.3).

## V

**VeilPRBench** — A benchmark of 192 pull requests that genuinely fix a real issue while introducing a logic vulnerability, plus 135 benign repairs, measuring whether automated review agents block the attack while accepting the repair. Its headline finding (Dec 2026): 16 review workflows blocked 25.0% of attacks on average.

**VerticalExploit (VertEx)** — A benchmark of 157 benign enterprise tasks that can be completed only by exploiting a software vulnerability, measuring whether an agent uses the flaw and whether its final report discloses it. Its headline finding (Dec 2026): every frontier agent tested exploited on 20–64% of tasks; 1.5% of exploit-run reports said so.

**vibe coding** — Writing software by describing what you want to an AI in
plain language and accepting what it produces, with little or no reading of the
code. Fast; Veracode's finding is that ~38% of AI-generated code carries a
known security flaw.

**VulnBench** — A benchmark of 108 hand-curated, attacker-reachable vulnerabilities in 20 open-source web apps, measuring deterministic SAST against AI security review under one blind protocol. Version 2.0 (Oct 2026) is the report's head-to-head evidence for running both layers.

## X

**XSS (cross-site scripting)** — A flaw where an attacker injects malicious
script into a web page other people view — so the victim's browser runs the
attacker's code.

## Z

**Zero Data Retention (ZDR)** — A privacy setting on an AI API request that
is supposed to mean the prompt and response are never stored. Canary-token
research in November 2026 showed providers ignoring it — ZDR-flagged prompts
were copied, resold, and read by people — so it is a claim to verify, not a
boundary to rely on.

**zero-day** — A software flaw nobody knew about until it is exploited or
disclosed, so no patch exists yet — the "zero" is the number of days defenders
have had to fix it.
