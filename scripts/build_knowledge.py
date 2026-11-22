#!/usr/bin/env python3
"""
Compile Avi Perera's complete sovereign knowledge ecosystem into src/data/knowledge.json:
  1. Core identity, stance, MHC/IHL, advisory, flagship, wisdom & publication pillars
  2. ALL published WordPress blog posts from https://aviperera.com + avi-research-archive/docs
  3. ALL substantive public website pages (Stance, About, My Story, CV, FAQ, Community / AI & Us,
     AI Resources Repository, AI Ethics Dashboard, AI Academy, Consulting, Research, Projects, etc.)
  4. AI Resources Repository (all 16 categories / 335 verified tools from awesome-ai-resources)
  5. AI Ethics Intelligence Dashboard v8.0 structured datasets (195-state treaty matrix, 36 frontier
     models, 50 LAWS systems, agentic/surveillance systems, 42 foundational papers, trajectories)
  6. SovDash & sister sites (sovdash.com, app.sovdash.com, sim.sovdash.com, 457 global regulations,
     100-system Global LAWS Open Dataset)
  7. ALL 54 public GitHub repositories under https://github.com/a-vip (local + GitHub API metadata)
  8. Curated International Law instruments, landmark AI/IHL caselaw & state accountability dossiers

Security guardrail: NEVER ingests .env files, credentials, private user JSONs, or confidential
operational implementation internals.
"""

from __future__ import annotations

import datetime
import html as html_lib
import json
import re
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = ROOT.parent
ARCHIVE_DOCS = WORKSPACE / "avi-research-archive" / "docs"
OUT_PATH = ROOT / "src" / "data" / "knowledge.json"
USER_AGENT = "AskAvi-KnowledgeCompiler/2.0 (+https://aviperera.com/ask-avi/)"


# ─────────────────────────────────────────────────────────────────────────────
# 1. Core Authoritative Pillars
# ─────────────────────────────────────────────────────────────────────────────

CORE_PILLARS: list[dict[str, Any]] = [
    {
        "id": "pillar-bio-identity",
        "title": "Avi Perera — International Lawyer, AI Policy Researcher & Intellectual Lineage",
        "category": "Advisory & Bio",
        "date": "2026-11-23",
        "url": "https://aviperera.com/about/",
        "doi": "",
        "keywords": [
            "avi perera", "international lawyer", "lawyer", "ai policy", "ai governance", "ihl",
            "biography", "about", "harrow", "london", "bangkok", "thailand", "da nang", "vietnam",
            "cambridge", "buckingham", "llb", "open university", "essex", "imperial", "northumbria",
            "google scholarship", "unidir", "unoda", "unrcpd", "royal society", "sovdash",
            "orcid", "wikidata", "background", "first generation", "contact", "email"
        ],
        "summary": (
            "Avi Perera is an international lawyer and longstanding AI policy and International Humanitarian "
            "Law (IHL) researcher, writer, and founder of SovDash, bridging London, Cambridge, Geneva, Bangkok, and Da Nang."
        ),
        "chunks": [
            (
                "Avi Perera is an international lawyer and longstanding AI policy and International Humanitarian Law (IHL) "
                "researcher. Raised in Harrow, London as the first in his family to attend university, he worked to self-fund "
                "his higher education across law, international relations, mathematics, computation, neuroscience, and philosophy: "
                "First Class Law LLB (University of Buckingham, Cohort High Achiever Award), First Class International Relations "
                "(University of Cambridge), Mathematics (The Open University and the University of Essex), Applied Mathematics "
                "for Machine Learning (Imperial College London), and Data Science & Artificial Intelligence (Northumbria University; "
                "2021 Google Scholarship)."
            ),
            (
                "With years of sustained work in AI policy, AI governance, autonomous weapons systems (LAWS), and international "
                "security, Avi has engaged directly with UNIDIR, UNODA, UNRCPD, the Campaign to Stop Killer Robots (including "
                "work on the Anticipatory Objection Registry and LAWS Simulator), and The Royal Society (online information "
                "ecosystems and algorithmic radicalisation), with research cited in UN General Assembly contexts."
            ),
            (
                "Dividing time across London, Geneva, Bangkok, and Da Nang — where he hosts the free weekly AI & Us Community "
                "Hub exploring AI, ethics, and society — Avi reflects on slowing down to look clearly ('London taught me how to "
                "hurry; Bangkok is teaching me how to slow down and look'), keeping an Evidence folder against imposter syndrome "
                "('Achievement is a receipt. Confidence is weather.'), and insisting on verifiable legal and technical accountability."
            ),
            (
                "Verified identifiers & portals: Website https://aviperera.com, Ask Avi https://aviperera.com/ask-avi/, "
                "SovDash https://sovdash.com, SovDash 3D OSINT Console https://app.sovdash.com, LAWS Simulator "
                "https://sim.sovdash.com, GitHub https://github.com/a-vip, ORCID 0009-0005-1903-6868, Wikidata Q140248356, "
                "Calendly https://calendly.com/aviperera/free-consultation, Email workwithavip@gmail.com."
            ),
        ],
    },
    {
        "id": "pillar-stance-ai",
        "title": "My Stance on Artificial Intelligence — Accountability Over Binary Hype",
        "category": "AI Governance",
        "date": "2026-11-01",
        "url": "https://aviperera.com/stance/",
        "doi": "",
        "keywords": [
            "stance", "my stance", "ai stance", "accountability", "doomsayer", "techno-optimist",
            "governance gap", "voluntary commitments", "corporate liability", "audit",
            "dual-use", "deepfakes", "critical infrastructure", "meaningful human control"
        ],
        "summary": (
            "Neither a techno-optimist nor an AI doomsayer: Avi advocates structural accountability, "
            "binding legal instruments, and mandatory pre-deployment oversight rather than voluntary industry PR."
        ),
        "chunks": [
            (
                "I am neither a techno-optimist nor an AI doomsayer. I am an academic, an international lawyer, and an AI "
                "governance researcher. AI is transformative across healthcare diagnostics, access to justice, scientific discovery, "
                "and global development — provided it is governed structurally. A system that cannot be audited cannot "
                "be governed; a system that cannot be governed cannot be trusted."
            ),
            (
                "Voluntary commitments are not governance. They are frameworks actors can abandon whenever departure "
                "is convenient — the performance of governance without its substance. The failure to govern AI effectively "
                "is not a technical problem waiting for a technical solution; it is a political will deficit actively "
                "cultivated by actors who benefit from the resulting vacuum."
            ),
            (
                "What is needed: (1) binding international instruments (particularly a LAWS treaty), (2) mandatory "
                "independent third-party pre-deployment risk assessment (like aviation or pharmaceuticals), "
                "(3) enforceable algorithmic audit rights, (4) director-level personal legal liability rather than "
                "diffused corporate blame, and (5) democratic legitimacy over closed industry-state consensus."
            ),
        ],
    },
    {
        "id": "pillar-mhc-laws",
        "title": "Meaningful Human Control (MHC), IHL Article 36 & Anticipatory Objection Registry",
        "category": "LAWS & IHL",
        "date": "2026-09-20",
        "url": "https://aviperera.com/stance/",
        "doi": "10.13140/RG.2.2.10288.67842",
        "keywords": [
            "meaningful human control", "mhc", "laws", "lethal autonomous weapons", "killer robots",
            "article 36", "additional protocol i", "ihl", "international humanitarian law", "martens clause",
            "distinction", "proportionality", "accountability gap", "flash war", "unidir", "ccw", "gge",
            "anticipatory objection registry", "human in the loop", "rubber stamp"
        ],
        "summary": (
            "Control is not a button; it is an architecture. MHC requires cognitive understanding, real intervention "
            "capacity before irreversible force, and traceable human legal responsibility."
        ),
        "chunks": [
            (
                "We cannot delegate the decision to kill to a machine. IHL principles of distinction, proportionality, "
                "and military necessity are not computational optimisation problems — they are contextual moral and legal "
                "judgements rooted in the Martens Clause ('laws of humanity' and 'dictates of public conscience'). "
                "Removing human judgement creates an accountability gap and 'flash war' escalation risk at machine speed."
            ),
            (
                "Why 'human in the loop' is insufficient: nominal human oversight at machine speed (such as reviewing "
                "machine-generated target lists in seconds) becomes a legal rubber stamp, not control. True Meaningful "
                "Human Control rests on three pillars: (1) Cognitive Understanding of system logic and context, "
                "(2) Operable Intervention Capacity with human timescale as a hard constraint, and (3) Traceable "
                "Responsibility back to identifiable commanders, developers, or deploying states."
            ),
            (
                "In academic work with UNIDIR ('Weapons that think must not decide', DOI: 10.13140/RG.2.2.10288.67842) "
                "and on the Anticipatory Objection Registry, Avi proposes enabling states to register advance legal "
                "objections to specific autonomous weapons configurations prior to deployment — building customary "
                "international law norms even when CCW consensus is obstructed."
            ),
        ],
    },
    {
        "id": "pillar-consulting-advisory",
        "title": "Independent AI Governance Advisory, Consulting, AI Academy & Agentic Launchpad",
        "category": "Advisory & Bio",
        "date": "2026-11-10",
        "url": "https://aviperera.com/consulting/",
        "doi": "",
        "keywords": [
            "consulting", "advisory", "hire", "work with avi", "consultation", "calendly",
            "eu ai act", "compliance", "defense compliance", "risk assessment", "agentic launchpad",
            "ai academy", "ai wave", "training", "cohort", "workshops", "seminars"
        ],
        "summary": (
            "Independent structural AI governance, defense/LAWS compliance, multi-jurisdictional regulatory strategy, "
            "plus the Applied AI Systems & Governance Academy, AI Wave Scorecard, and Agentic Launchpad."
        ),
        "chunks": [
            (
                "Avi's advisory practice focuses strictly on high-stakes structural governance — not post-hoc PR or "
                "vendor-captured checklists. Three core advisory domains: (1) Lethal Autonomous Weapons Systems (LAWS) "
                "& defense compliance with Meaningful Human Control and IHL Article 36 criteria; (2) Global AI Regulation "
                "& Compliance Strategy (EU AI Act, Council of Europe CETS 225, UNESCO, UN mandates); and (3) Institutional "
                "AI Governance & Algorithmic Auditing Architectures."
            ),
            (
                "Alongside policy advisory, Avi runs the Applied AI Systems & Governance Academy (aviperera.com/ai-academy/ — "
                "Interactive Meta-Learning Lab, 4-Week Cohort, and Corporate Seminars), the AI Wave Scorecard (aviperera.com/ai-wave/), "
                "and Agentic Launchpad, helping executives, legal leaders, researchers, and builders move from passive AI consumption "
                "to shipping governed agentic systems. Consultations can be booked at https://calendly.com/aviperera/free-consultation "
                "or via https://aviperera.com/contact/."
            ),
        ],
    },
    {
        "id": "pillar-flagship-projects",
        "title": "Flagship Software Ecosystem: SovDash, AI Ethics Dashboard, Lex Machina, LAWS Simulator, Echo Realm & Suiji",
        "category": "Dashboards & Apps",
        "date": "2026-11-23",
        "url": "https://aviperera.com/projects/",
        "doi": "",
        "keywords": [
            "projects", "github", "sovdash", "ai ethics dashboard", "ai resources", "lex machina", "mcp",
            "laws simulator", "echo realm", "echo chamber simulator", "suiji", "go", "rankscope", "athena",
            "global ai policy tracker", "ai policy timeline", "ai wave scorecard", "site health verifier", "tools"
        ],
        "summary": (
            "Over 50 open-source systems spanning 3D geopolitical OSINT (SovDash), AI Ethics Intelligence Dashboard, "
            "AI Resources Repository (335 tools), legal MCP infrastructure (Lex Machina), LAWS Simulator, Echo Realm, and Suiji."
        ),
        "chunks": [
            (
                "Key flagship platforms built by Avi Perera: (1) SovDash (https://sovdash.com & https://app.sovdash.com) — "
                "a Next.js + CesiumJS 3D globe geopolitical OSINT/SIGINT telemetry console mapping 6,131 ATLAS global data centers, "
                "undersea cables, pipelines, GPS jamming heatmaps, and 457 AI regulations; (2) AI Ethics Intelligence Dashboard "
                "(https://aviperera.com/ai-ethics-dashboard/) — tracking 195-state LAWS treaty stances, 36 frontier models, 50 autonomous "
                "weapons systems, and surveillance incidents; (3) The Definitive AI Resources Repository (https://aviperera.com/ai-resources/) — "
                "335 verified tools across 16 categories; (4) Lex Machina & Lex Machina Pro — self-updating legal Git corpus & FastMCP server; "
                "(5) LAWS Simulator (https://sim.sovdash.com) — interactive IHL Article 36 targeting simulator."
            ),
            (
                "Additional interactive tools & research infrastructure: Global AI Policy Tracker (aviperera.com/ai-policy-tracker/), "
                "Global AI Policy Timeline (aviperera.com/ai-policy-timeline/), Ask Avi (aviperera.com/ask-avi/), "
                "AI Academy (aviperera.com/ai-academy/), AI Wave Scorecard (aviperera.com/ai-wave/), RankScope (aviperera.com/rankscope/), "
                "Global LAWS Open Dataset (100 systems), LAWS Regulatory Radar, Academic Citation Sentinel, GEO Knowledge Sentinel, "
                "Athena Voice Bot Evaluator, Site Health Verifier, AI Connections, Echo Chamber Simulator, The Echo Realm RPG "
                "(a-vip.github.io/echo-realm/), and Suiji (粋碁 — Go/Weiqi AI learning dojo)."
            ),
        ],
    },
    {
        "id": "pillar-personal-wisdom",
        "title": "Personal Philosophy, Resilience, Context & Practical Wisdom",
        "category": "Essays & Philosophy",
        "date": "2026-10-15",
        "url": "https://aviperera.com/from-imposter-syndrome-to-evidence-why-my-once-upon-a-time-ig-story-hit-home/",
        "doi": "",
        "keywords": [
            "wisdom", "advice", "imposter syndrome", "confidence", "evidence", "humility",
            "context", "books", "reading", "infinite game", "finite game", "resilience",
            "harrow", "bangkok", "thailand", "burnout", "focus", "life advice", "career"
        ],
        "summary": (
            "Avi's reflections on imposter syndrome, keeping an Evidence folder, finite vs infinite games, "
            "the importance of context, slowing down to see clearly, and playing long-horizon craft."
        ),
        "chunks": [
            (
                "On imposter syndrome and self-doubt: 'Achievement and confidence are not twins. Achievement is a receipt. "
                "Confidence is weather. You can have a drawer full of receipts and still wake up to rain.' Rather than relying "
                "on hollow affirmations, Avi keeps a concrete Evidence folder — notes, invitations, solved problems — to calibrate "
                "against an unfair inner narrator: 'Recognition is a compass, not a crown.' And on humility: 'I confused humility "
                "with self-erasure. Real humility sounds more like this: this is true, and I will still listen.'"
            ),
            (
                "On context and rigour: Avi frequently warns against 'linguistic superposition' — sweeping claims stripped of "
                "time, place, data provenance, and structural history ('The Wonderful World of Context'). He advocates picking up "
                "books over passive scrolling, thinking in Infinite Games (James P. Carse — playing to keep learning and keep the "
                "game alive rather than chasing brittle finite status), and rejecting cheap digital distractions that erode sovereignty."
            ),
        ],
    },
    {
        "id": "pillar-interactive-labs",
        "title": "Interactive Simulations & Strategic Games: Suiji (Go), Echo Realm, Echo Chamber & LAWS Simulator",
        "category": "Dashboards & Apps",
        "date": "2026-11-13",
        "url": "https://a-vip.github.io/echo-realm/",
        "doi": "",
        "keywords": [
            "suiji", "go", "weiqi", "baduk", "echo realm", "rpg", "simulation", "game",
            "cognitive inoculation", "socratic", "tsumego", "echo chamber", "ai connections",
            "strategy", "interactive", "learning", "laws simulator"
        ],
        "summary": (
            "Why Avi builds playable simulations and strategic dojos — from Suiji (Go/Weiqi) to The Echo Realm RPG, "
            "Echo Chamber Simulator, and LAWS Simulator — to turn abstract governance and cognitive risks into lived intuition."
        ),
        "chunks": [
            (
                "Avi believes passive essays alone rarely change intuition, so he builds interactive systems where people "
                "experience structural dynamics firsthand: The Echo Realm (a 32-bit action RPG exploring echo chambers, "
                "Socratic dialogue, and cognitive inoculation against polarisation), Echo Chamber Simulator (where players "
                "balance outrage harvesting against societal collapse), AI Connections (daily AI governance taxonomy puzzles), "
                "and LAWS Simulator (sim.sovdash.com — Article 36 targeting latency simulation)."
            ),
            (
                "Suiji (粋碁) is Avi's modern Go (Weiqi / Baduk) strategic analysis platform and interactive AI learning dojo "
                "featuring guided beginner tours, plain-English vs Japanese terminology toggles, tactical drills (ladders, nets, "
                "snapbacks), tsumego puzzle labs, and top-3 Ask Coach move analysis — reflecting his appreciation for deep strategic clarity."
            ),
        ],
    },
    {
        "id": "pillar-publications-dois",
        "title": "DOI-Indexed Scholarly Publications, UNIDIR Work & Academic Profiles",
        "category": "LAWS & IHL",
        "date": "2026-10-01",
        "url": "https://aviperera.com/research/",
        "doi": "10.13140/RG.2.2.10288.67842",
        "keywords": [
            "publications", "papers", "doi", "researchgate", "orcid", "google scholar",
            "unidir", "radicalisation", "compliance", "gdpr", "third world", "social media",
            "critical thinking", "bibliography", "cite", "academic"
        ],
        "summary": (
            "Complete index of Avi Perera's DOI-registered conference posters, working papers, preprints, "
            "and scholarly profiles across ResearchGate, ORCID, Google Scholar, and Cambridge Academia.edu."
        ),
        "chunks": [
            (
                "Selected DOI-indexed works by Avi Perera: (1) 'Weapons that think must not decide: Enforcing meaningful "
                "human control in warfare' (2025, UNIDIR Global Conference on AI, Security and Ethics, Geneva — DOI: 10.13140/RG.2.2.10288.67842); "
                "(2) 'The Algorithmic Reshaping of Radicalisation Pathways and its Democratic Implications' (2025 — DOI: 10.13140/RG.2.2.15350.92489); "
                "(3) 'Why Do States Comply With International Agreements and Treaties (GDPR Case Study)' (2025 — DOI: 10.13140/RG.2.2.12596.31360)."
            ),
            (
                "(4) 'The Myth of the Third World: Why We Must Abandon the Language of Empire' (2025 — DOI: 10.13140/RG.2.2.15112.89603); "
                "(5) 'Research Report on Social Media Impacts on Critical Thinking and Academic Achievements' (2023 — DOI: 10.13140/RG.2.2.21829.51684). "
                "Profiles: ORCID 0009-0005-1903-6868, ResearchGate (Avi-Perera), Google Scholar, Cambridge Academia.edu."
            ),
        ],
    },
]


# ─────────────────────────────────────────────────────────────────────────────
# Text Cleaning & Chunking Helpers
# ─────────────────────────────────────────────────────────────────────────────

STOP_KW = {
    "the", "and", "for", "with", "from", "into", "that", "this", "what", "how",
    "why", "are", "not", "new", "your", "our", "all", "can", "about", "has", "was",
    "2024", "2025", "2026", "which", "their", "there", "these", "those", "where",
    "would", "could", "should", "being", "having", "other", "between", "more", "most",
    "also", "been", "were", "will", "just", "than", "then", "when", "they", "them",
    "over", "such", "only", "very", "here", "make", "used", "using", "http", "https",
    "www", "com", "html", "page", "click", "read", "view", "open", "explore", "learn",
}

NOISE_LINE_RES = [
    re.compile(r"i like cookies", re.I),
    re.compile(r"accept all cookies|cookie settings|manage consent", re.I),
    re.compile(r"skip to content|skip to main", re.I),
    re.compile(r"table of contents\s*$", re.I),
    re.compile(r"^\s*share (this|on|via)\b", re.I),
    re.compile(r"^\s*subscribe to (my|our|the) newsletter\b", re.I),
    re.compile(r"^\s*leave a (reply|comment)\b", re.I),
    re.compile(r"^\s*previous post|next post\s*$", re.I),
    re.compile(r"^\s*explore more\s*$", re.I),
    re.compile(r"^\s*call to action|secondary button\s*$", re.I),
    re.compile(r"^\s*no projects match that filter", re.I),
    re.compile(r"confidentiality level:\s*internal operational blueprint", re.I),
]


def fetch_url_text(url: str, timeout: int = 12) -> str | None:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status >= 400:
                return None
            return resp.read().decode("utf-8", errors="ignore")
    except Exception:
        return None


def fetch_json(url: str, timeout: int = 15) -> Any:
    raw = fetch_url_text(url, timeout=timeout)
    if not raw:
        return None
    try:
        return json.loads(raw)
    except Exception:
        return None


def norm_url(url: str) -> str:
    return re.sub(r"/+$", "", re.sub(r"^https?://(www\.)?", "", (url or "").strip(), flags=re.I)).lower()


def clean_html_to_blocks(raw_html: str, extract_main: bool = False) -> list[tuple[str, str]]:
    """Strip scripts/styles/chrome and return list of (heading, paragraph_text) pairs."""
    doc = raw_html or ""
    if extract_main:
        m = re.search(r"<main\b[^>]*>([\s\S]*?)</main>", doc, re.I) or re.search(
            r"<article\b[^>]*>([\s\S]*?)</article>", doc, re.I
        )
        if m:
            doc = m.group(1)

    # Remove non-content elements & Kadence TOC / cookie banners / forms
    doc = re.sub(
        r"<(script|style|noscript|svg|canvas|iframe|nav|header|footer|form|button|select|option)\b[^>]*>[\s\S]*?</\1>",
        " ",
        doc,
        flags=re.I,
    )
    doc = re.sub(r"<div[^>]*class=\"[^\"]*(?:kb-table-of-content|cmplz-|cookie|sharedaddy|related-posts|post-navigation)[^\"]*\"[^>]*>[\s\S]*?</div>", " ", doc, flags=re.I)
    doc = re.sub(r"<!--[\s\S]*?-->", " ", doc)
    # Strip shortcodes
    doc = re.sub(r"\[/?[a-zA-Z0-9_-]+(?:\s[^\]]*)?\]", " ", doc)

    # Mark headings and block boundaries
    doc = re.sub(r"<(h[1-4])\b[^>]*>([\s\S]*?)</\1>", lambda m: f"\n@@H@@ {re.sub(r'<[^>]+>', ' ', m.group(2))} @@ENDH@@\n", doc, flags=re.I)
    doc = re.sub(r"</?(p|div|li|blockquote|tr|section|article|dt|dd|br)\b[^>]*>", "\n", doc, flags=re.I)
    doc = re.sub(r"<[^>]+>", " ", doc)
    doc = html_lib.unescape(doc)
    doc = doc.replace("\u00a0", " ")

    blocks: list[tuple[str, str]] = []
    current_heading = ""
    for raw_line in doc.splitlines():
        line = re.sub(r"[ \t]+", " ", raw_line).strip()
        if not line:
            continue
        hm = re.match(r"^@@H@@\s*(.*?)\s*@@ENDH@@$", line)
        if hm:
            cand = re.sub(r"\s+", " ", hm.group(1)).strip(" :|·•-")
            if 2 <= len(cand) <= 130 and not any(rx.search(cand) for rx in NOISE_LINE_RES):
                current_heading = cand
            continue
        line = line.replace("@@H@@", "").replace("@@ENDH@@", "").strip()
        if len(line) < 28:
            continue
        if any(rx.search(line) for rx in NOISE_LINE_RES):
            continue
        # Skip raw CSS leaks
        if "{" in line and "}" in line and (":" in line or ".kb-" in line or "@media" in line):
            continue
        blocks.append((current_heading, line))
    return blocks


def blocks_to_summary_and_chunks(
    blocks: list[tuple[str, str]],
    max_chunks: int = 6,
    max_chunk_chars: int = 560,
    max_total_chars: int = 2400,
) -> tuple[str, list[str]]:
    seen_norm: set[str] = set()
    merged_paras: list[str] = []
    last_heading_used = ""

    for heading, text in blocks:
        norm = re.sub(r"\W+", "", text.lower())[:90]
        if not norm or norm in seen_norm:
            continue
        seen_norm.add(norm)
        if heading and heading != last_heading_used and not text.lower().startswith(heading.lower()):
            para = f"{heading}: {text}"
            last_heading_used = heading
        else:
            para = text
        merged_paras.append(para)

    if not merged_paras:
        return "", []

    # Pack paragraphs into cohesive chunks up to max_chunk_chars
    chunks: list[str] = []
    buf = ""
    total = 0

    for para in merged_paras:
        if len(chunks) >= max_chunks or total >= max_total_chars:
            break
        if len(para) > max_chunk_chars:
            para = para[:max_chunk_chars].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
        if not buf:
            buf = para
        elif len(buf) + len(para) + 1 <= max_chunk_chars:
            buf = f"{buf} {para}"
        else:
            chunks.append(buf)
            total += len(buf)
            buf = para

    if buf and len(chunks) < max_chunks and total < max_total_chars:
        chunks.append(buf)

    first = chunks[0] if chunks else merged_paras[0]
    summary = first[:320].rsplit(" ", 1)[0].rstrip(" ,;:") + "…" if len(first) > 320 else first
    return summary, chunks


def clean_markdown_body(raw: str) -> str:
    raw = re.sub(r"^---\s*\n.*?\n---\s*\n", "", raw, count=1, flags=re.DOTALL)
    raw = re.sub(r"<link[^>]*>\s*", "", raw)
    raw = re.sub(r">\s*\[!NOTE\].*?(?:\n\s*---|\n\n)", "\n", raw, flags=re.DOTALL)
    raw = re.sub(r"\.kb-table-of-content[^\n]*\n?", "", raw)
    raw = re.sub(r"\*Citation:.*$", "", raw, flags=re.DOTALL)
    # Remove HTML badges/images/shields in READMEs
    raw = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", raw)
    raw = re.sub(r"<img\b[^>]*>", "", raw, flags=re.I)
    raw = re.sub(r"<a\b[^>]*>\s*</a>", "", raw, flags=re.I)
    # Strip obsidian wikilinks [[Target|Label]] or [[Target]] cleanly
    raw = re.sub(r"\[\[[^\]|]+\|([^\]]+)\]\]", r"\1", raw)
    raw = re.sub(r"\[\[([^\]]+)\]\]", r"\1", raw)
    # Strip markdown links while keeping label
    raw = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", raw)
    # Remove fenced code blocks > 200 chars (avoid noise while keeping short snippets)
    raw = re.sub(r"```[\s\S]*?```", lambda m: "" if len(m.group(0)) > 160 else m.group(0), raw)
    # Strip remaining HTML tags
    raw = re.sub(r"<(script|style|svg)[^>]*>[\s\S]*?</\1>", " ", raw, flags=re.I)
    raw = re.sub(r"<[^>]+>", " ", raw)
    raw = html_lib.unescape(raw)
    raw = re.sub(r"(?m)^\*\s*$", "", raw)
    raw = re.sub(r"(?m)^\|[\s:\-|]+\|\s*$", "", raw)
    raw = re.sub(r"\n{3,}", "\n\n", raw)
    return raw.strip()


def extract_frontmatter(raw: str) -> dict[str, str]:
    m = re.match(r"^---\s*\n(.*?)\n---", raw, flags=re.DOTALL)
    meta: dict[str, str] = {}
    if not m:
        return meta
    for line in m.group(1).splitlines():
        kv = re.match(r'^([a-zA-Z0-9_]+):\s*"?(.*?)"?\s*$', line)
        if kv:
            meta[kv.group(1)] = kv.group(2).replace('\\"', '"')
    return meta


def markdown_to_summary_and_chunks(
    cleaned: str,
    max_chunks: int = 5,
    max_chunk_chars: int = 540,
    max_total_chars: int = 2100,
) -> tuple[str, list[str]]:
    blocks_raw = [b.strip() for b in re.split(r"\n\s*\n", cleaned) if b.strip()]
    pairs: list[tuple[str, str]] = []
    current_heading = ""
    for b in blocks_raw:
        if b.startswith("# "):
            continue
        if b == "---" or b == "***":
            continue
        if b.startswith("#"):
            current_heading = re.sub(r"^#+\s*", "", b).strip()
            continue
        p = re.sub(r"\s*\n\s*", " ", b).strip()
        p = re.sub(r"\s*\|\s*", " · ", p).strip(" ·")
        p = re.sub(r"\*{2,}", "**", p)
        if p.count("**") % 2 != 0:
            p = p.replace("**", "")
        if len(p) < 35:
            continue
        if any(rx.search(p) for rx in NOISE_LINE_RES):
            continue
        pairs.append((current_heading, p))
    return blocks_to_summary_and_chunks(
        pairs,
        max_chunks=max_chunks,
        max_chunk_chars=max_chunk_chars,
        max_total_chars=max_total_chars,
    )


def extract_keywords(title: str, slug: str, text: str, extra: list[str] | None = None) -> list[str]:
    base = re.findall(r"[a-z0-9]{2,}", f"{title} {slug}".lower())
    words = [w for w in base if w not in STOP_KW and len(w) >= 3]
    body_tokens = re.findall(r"[a-z]{4,}", text.lower())
    freq: dict[str, int] = {}
    for t in body_tokens:
        if t in STOP_KW:
            continue
        freq[t] = freq.get(t, 0) + 1
    top_body = [k for k, _ in sorted(freq.items(), key=lambda x: -x[1])[:10]]
    seen: set[str] = set()
    merged: list[str] = []
    for item in (extra or []) + words + top_body:
        tok = item.strip().lower()
        if tok and tok not in seen:
            seen.add(tok)
            merged.append(tok)
    return merged[:20]


def infer_post_category(slug: str, title: str, wp_cats: list[str] | None = None) -> str:
    s = f"{slug} {title} {' '.join(wp_cats or [])}".lower()
    if any(k in s for k in [
        "drone", "uav", "ugv", "usv", "missile", "munitions", "reaper", "harpy", "lancet",
        "kargu", "roadrunner", "altius", "ghost-bat", "smash-2000", "lavender", "gotham",
        "maven", "clearview", "predpol", "okhotnik", "humanoid", "mule", "unitree", "skystriker",
        "lanius", "seagull", "arion-smet", "sharp-claw", "fedor", "v-bat", "strix", "mako",
        "kyb", "x5", "veter", "norinco", "phantom-mk"
    ]):
        return "Military AI Systems"
    if any(k in s for k in [
        "autonomous-weapon", "killer-robots", "human-control", "disarmament", "un-vote",
        "un-playbook", "kill-chain", "battlefield", "warfare", "war ", "abliteration",
        "ihl", "execution-livestream", "dictator"
    ]):
        return "LAWS & IHL"
    if any(k in s for k in [
        "book-summary", "book notes", "superintelligence", "human-compatible",
        "alignment-problem", "why-nations-fail", "perfection-trap", "finite-and-infinite",
        "lean-startup", "4-hour-workweek", "atomic-habits", "factfulness"
    ]):
        return "Book Notes"
    if any(k in s for k in [
        "diffusion", "gemma", "antigravity", "schema", "jstor", "airesources", "php2shell",
        "render-blocking", "notion", "shopify", "hosting", "website-builders", "5g", "vpn", "convertkit"
    ]):
        return "Tech & AI Systems"
    if any(k in s for k in [
        "governance", "policy", "regulation", "ethics", "fairness", "copyright", "medicare",
        "recruitment", "healthcare", "employment", "compliance", "waic", "un-2026",
        "immigration", "gdpr", "privacy", "explainable", "algorithmic-bias", "responsible-ai",
        "cold-war", "character-ai", "bankruptcy"
    ]):
        return "AI Governance"
    return "Essays & Philosophy"


# ─────────────────────────────────────────────────────────────────────────────
# 2. All Published Blog Posts (Live WordPress REST API + Local Research Archive)
# ─────────────────────────────────────────────────────────────────────────────

def load_all_blog_posts() -> list[dict[str, Any]]:
    entries_by_url: dict[str, dict[str, Any]] = {}

    # 2A. Local avi-research-archive markdown dossiers (clean markdown + DOIs)
    if ARCHIVE_DOCS.exists():
        for path in sorted(ARCHIVE_DOCS.glob("*.md")):
            if path.name.lower() == "index.md":
                continue
            raw = path.read_text(encoding="utf-8", errors="ignore")
            meta = extract_frontmatter(raw)
            slug = meta.get("slug") or path.stem
            title = html_lib.unescape(meta.get("title") or slug.replace("-", " ").title()).strip()
            date = (meta.get("date") or "")[:10]
            url = meta.get("canonical_url") or f"https://aviperera.com/{slug}/"
            cleaned = clean_markdown_body(raw)
            summary, chunks = markdown_to_summary_and_chunks(cleaned, max_chunks=5, max_total_chars=2000)
            if not chunks:
                continue
            doi_match = re.search(r"(10\.13140/RG\.[0-9.]+)", raw)
            doi_val = doi_match.group(1).rstrip(").,;:") if doi_match else ""
            entries_by_url[norm_url(url)] = {
                "id": f"doc-{slug}",
                "title": title,
                "category": infer_post_category(slug, title),
                "date": date,
                "url": url,
                "doi": doi_val,
                "keywords": extract_keywords(title, slug, cleaned),
                "summary": summary,
                "chunks": chunks,
            }

    # 2B. Live WordPress REST API — ALL published posts across all pages
    cat_map: dict[int, str] = {}
    cats_raw = fetch_json("https://aviperera.com/wp-json/wp/v2/categories?per_page=100&_fields=id,name")
    if isinstance(cats_raw, list):
        for c in cats_raw:
            if isinstance(c, dict) and "id" in c and "name" in c:
                cat_map[int(c["id"])] = html_lib.unescape(str(c["name"]))

    tag_map: dict[int, str] = {}
    for tpage in (1, 2, 3):
        tags_raw = fetch_json(f"https://aviperera.com/wp-json/wp/v2/tags?per_page=100&page={tpage}&_fields=id,name")
        if not isinstance(tags_raw, list) or not tags_raw:
            break
        for t in tags_raw:
            if isinstance(t, dict) and "id" in t and "name" in t:
                tag_map[int(t["id"])] = html_lib.unescape(str(t["name"]))
        if len(tags_raw) < 100:
            break

    wp_added = 0
    wp_enriched = 0
    for page_num in range(1, 10):
        posts = fetch_json(
            f"https://aviperera.com/wp-json/wp/v2/posts?per_page=100&page={page_num}"
            f"&_fields=id,slug,date,link,title,content,excerpt,categories,tags"
        )
        if not isinstance(posts, list) or not posts:
            break
        for p in posts:
            url = str(p.get("link") or "").strip()
            if not url:
                continue
            nu = norm_url(url)
            slug = str(p.get("slug") or f"post-{p.get('id')}")
            title = html_lib.unescape(re.sub(r"<[^>]+>", "", str((p.get("title") or {}).get("rendered") or ""))).strip()
            if not title:
                continue
            date = str(p.get("date") or "")[:10]
            wp_cats = [cat_map[cid] for cid in (p.get("categories") or []) if cid in cat_map]
            wp_tags = [tag_map[tid] for tid in (p.get("tags") or []) if tid in tag_map]

            if nu in entries_by_url:
                # Merge WP tags/categories into existing archive entry's keywords
                existing = entries_by_url[nu]
                merged_kw = list(dict.fromkeys(existing["keywords"] + [w.lower() for w in wp_cats + wp_tags]))[:20]
                existing["keywords"] = merged_kw
                if date and not existing.get("date"):
                    existing["date"] = date
                wp_enriched += 1
                continue

            raw_html = str((p.get("content") or {}).get("rendered") or "")
            blocks = clean_html_to_blocks(raw_html, extract_main=False)
            summary, chunks = blocks_to_summary_and_chunks(blocks, max_chunks=6, max_total_chars=2300)
            if not chunks:
                exc = html_lib.unescape(re.sub(r"<[^>]+>", " ", str((p.get("excerpt") or {}).get("rendered") or ""))).strip()
                if exc:
                    summary = exc[:320]
                    chunks = [exc[:540]]
                else:
                    continue

            doi_match = re.search(r"(10\.13140/RG\.[0-9.]+)", raw_html)
            doi_val = doi_match.group(1).rstrip(").,;:") if doi_match else ""
            safe_slug = re.sub(r"[^a-z0-9-]+", "-", slug.lower()).strip("-")[:72]
            entries_by_url[nu] = {
                "id": f"post-{safe_slug}",
                "title": title,
                "category": infer_post_category(slug, title, wp_cats),
                "date": date,
                "url": url,
                "doi": doi_val,
                "keywords": extract_keywords(title, slug, " ".join(chunks), extra=[w.lower() for w in wp_cats + wp_tags]),
                "summary": summary,
                "chunks": chunks,
            }
            wp_added += 1
        if len(posts) < 100:
            break

    print(f"  [Blog Posts] Total={len(entries_by_url)} (live WP newly added={wp_added}, archive enriched={wp_enriched})")
    return list(entries_by_url.values())


# ─────────────────────────────────────────────────────────────────────────────
# 3. Substantive Website Pages on aviperera.com (Live Rendered HTML + Templates)
# ─────────────────────────────────────────────────────────────────────────────

SITE_PAGES_SPEC: list[dict[str, Any]] = [
    {"slug": "stance", "title": "My Stance on Artificial Intelligence (Full Position Statement)", "category": "AI Governance", "max_chunks": 10, "max_chars": 4800, "extra_kw": ["stance", "my stance", "position statement", "accountability", "doomsayer", "techno-optimist", "voluntary commitments", "corporate liability", "meaningful human control"]},
    {"slug": "about", "title": "About Avi Perera — Multidisciplinary Researcher, International Lawyer & AI Policy Advisor", "category": "Advisory & Bio", "max_chunks": 8, "max_chars": 3800, "extra_kw": ["about", "about me", "avi perera", "international lawyer", "ai policy", "cambridge", "buckingham", "biography"]},
    {"slug": "my-story", "title": "My Story — Avi Perera's Personal & Academic Journey", "category": "Advisory & Bio", "max_chunks": 8, "max_chars": 3800, "extra_kw": ["my story", "personal story", "harrow", "first generation", "journey", "cambridge", "bangkok", "biography"]},
    {"slug": "cv", "title": "Curriculum Vitae (CV) — Avi Perera (International Law, AI Policy & Quantitative Training)", "category": "Advisory & Bio", "max_chunks": 7, "max_chars": 3200, "extra_kw": ["cv", "resume", "curriculum vitae", "international lawyer", "education", "qualifications", "experience", "awards"]},
    {"slug": "faq", "title": "Frequently Asked Questions (FAQ) About Avi Perera", "category": "Advisory & Bio", "max_chunks": 10, "max_chars": 4600, "extra_kw": ["faq", "frequently asked questions", "who is avi", "background", "specialisms", "consulting", "research"]},
    {"slug": "community", "title": "Community Hub — Free Weekly AI, Ethics & Society Circle (Da Nang & Worldwide)", "category": "Community & Events", "max_chunks": 8, "max_chars": 3800, "extra_kw": ["community", "community hub", "ai and us", "ai & us", "da nang", "reality", "sundays", "whatsapp", "meetup", "weekly"]},
    {"slug": "ai-and-us", "title": "AI & Us — Weekly Public Discussions on AI, Ethics & Society (REALITY Da Nang)", "category": "Community & Events", "max_chunks": 6, "max_chars": 2800, "extra_kw": ["ai and us", "ai & us", "community", "da nang", "reality", "season 1", "season 2", "mit openai", "companion ai"]},
    {"slug": "ai-academy", "title": "Applied AI Systems & Governance Academy — Meta-Learning Lab, 4-Week Cohort & Seminars", "category": "AI Governance", "max_chunks": 7, "max_chars": 3200, "extra_kw": ["ai academy", "academy", "cohort", "corporate seminars", "meta-learning", "training", "course", "executives"]},
    {"slug": "consulting", "title": "Strategic AI Governance & International Law Advisory (Consulting)", "category": "Advisory & Bio", "max_chunks": 6, "max_chars": 2800, "extra_kw": ["consulting", "advisory", "hire avi", "strategic ai governance", "eu ai act", "defense compliance", "calendly"]},
    {"slug": "research", "title": "Research & Publications Portfolio — Policy Reports, Working Papers & Preprints", "category": "LAWS & IHL", "max_chunks": 6, "max_chars": 2600, "extra_kw": ["research", "publications", "papers", "unidir", "doi", "academic portfolio", "working papers"]},
    {"slug": "projects", "title": "Projects — Interactive Software Architectures & Sovereign Research Infrastructure", "category": "Dashboards & Apps", "max_chunks": 6, "max_chars": 2800, "extra_kw": ["projects", "software", "webapps", "sovdash", "lex machina", "rankscope", "echo realm", "suiji", "open source"]},
    {"slug": "aisafety", "title": "Making AI Safe — Structural AI Safety & Guardrails Analysis", "category": "AI Governance", "max_chunks": 7, "max_chars": 3200, "extra_kw": ["ai safety", "aisafety", "alignment", "guardrails", "oversight", "risks", "safety framework"]},
    {"slug": "aiweapons", "title": "Global Autonomous Weapons Proliferation — Tracking Algorithmic Agency in Modern Combat", "category": "LAWS & IHL", "max_chunks": 5, "max_chars": 2200, "extra_kw": ["ai weapons", "autonomous weapons", "proliferation", "military ai", "combat", "laws"]},
    {"slug": "systems-database", "title": "Autonomous Weapons Systems Database — Global Military AI Profiles", "category": "Military AI Systems", "max_chunks": 5, "max_chars": 2200, "extra_kw": ["systems database", "autonomous weapons", "military ai", "drones", "loitering munitions", "countries"]},
    {"slug": "ai-policy-timeline", "title": "The Global AI Policy Timeline (1899–2030) — History of AI Regulation & International Law", "category": "AI Governance", "max_chunks": 8, "max_chars": 3600, "extra_kw": ["ai policy timeline", "timeline", "history of ai regulation", "treaties", "hague", "geneva", "eu ai act", "un"]},
    {"slug": "ai-policy-tracker", "title": "Global AI Policy Tracker — Live International AI Regulation Map", "category": "AI Governance", "max_chunks": 4, "max_chars": 1600, "extra_kw": ["ai policy tracker", "policy tracker", "global ai regulation", "map", "legislation", "treaties"]},
    {"slug": "wall-of-shame", "title": "The Wall of Shame — Accountability Warnings & Documented Conduct", "category": "Essays & Philosophy", "max_chunks": 4, "max_chars": 1600, "extra_kw": ["wall of shame", "accountability", "warnings"]},
    {"slug": "law", "title": "Law Hub — Legal Insights, Case Studies & International Jurisprudence", "category": "LAWS & IHL", "max_chunks": 4, "max_chars": 1600, "extra_kw": ["law", "legal insights", "jurisprudence", "international law", "ihl", "case studies"]},
    {"slug": "international-relations", "title": "International Relations Hub — Global Politics, Diplomacy & Strategic Governance", "category": "Essays & Philosophy", "max_chunks": 4, "max_chars": 1600, "extra_kw": ["international relations", "ir", "diplomacy", "geopolitics", "cambridge", "global politics"]},
    {"slug": "ai", "title": "Artificial Intelligence Hub — AI Governance, Military AI & Technical Systems", "category": "AI Governance", "max_chunks": 4, "max_chars": 1600, "extra_kw": ["artificial intelligence", "ai hub", "ai writing", "governance", "safety"]},
    {"slug": "website", "title": "Bespoke Web Development & Digital Experiences by Avi Perera", "category": "Advisory & Bio", "max_chunks": 5, "max_chars": 2200, "extra_kw": ["website", "web development", "bespoke", "digital experiences", "design", "engineering"]},
    {"slug": "contact", "title": "Contact Avi Perera — Consulting, Partnerships, Speaking & Media", "category": "Advisory & Bio", "max_chunks": 4, "max_chars": 1600, "extra_kw": ["contact", "email", "calendly", "speaking", "consulting", "partnerships", "workwithavip"]},
    {"slug": "home", "title": "aviperera.com — Home Portal Overview", "category": "Advisory & Bio", "max_chunks": 5, "max_chars": 2000, "extra_kw": ["aviperera", "homepage", "portal", "writer", "lawyer", "ai researcher"]},
    {"slug": "ultimate-ai-cheat-sheet", "title": "The Ultimate 2026 AI Productivity Toolkit & Cheat Sheet", "category": "AI Resources", "max_chunks": 5, "max_chars": 2200, "extra_kw": ["cheat sheet", "ultimate ai cheat sheet", "productivity toolkit", "ai stack", "workflows", "prompts"]},
    {"slug": "sovereign-intelligence-dashboard1-2", "title": "Sovereign Intelligence & Ethics Dashboard v2.2 Archive Page", "category": "Dashboards & Apps", "max_chunks": 4, "max_chars": 1600, "extra_kw": ["sovereign intelligence dashboard", "ethics dashboard", "telemetry", "v2.2"]},
    {"slug": "book-notes", "title": "Book Notes Hub — Avi Perera's Curated Reading Summaries & Highlights", "category": "Book Notes", "max_chunks": 4, "max_chars": 1500, "extra_kw": ["book notes", "reading", "books", "summaries", "highlights"]},
    {"slug": "studying", "title": "Studying Hub — Academic Strategy, Deep Learning & First-Class Methods", "category": "Essays & Philosophy", "max_chunks": 3, "max_chars": 1200, "extra_kw": ["studying", "study", "academic", "university", "self-esteem"]},
    {"slug": "habits", "title": "Habits Hub — Deliberate Routines & Long-Horizon Craft", "category": "Essays & Philosophy", "max_chunks": 3, "max_chars": 1200, "extra_kw": ["habits", "routines", "discipline", "atomic habits"]},
    {"slug": "productivity", "title": "Productivity Hub — Systems, Notion Workflows & Focus", "category": "Essays & Philosophy", "max_chunks": 3, "max_chars": 1200, "extra_kw": ["productivity", "notion", "focus", "workflows", "deep work"]},
    {"slug": "tech", "title": "Tech Hub — Software Engineering, Tools & Web Performance", "category": "Tech & AI Systems", "max_chunks": 3, "max_chars": 1200, "extra_kw": ["tech", "tools", "software", "engineering"]},
    {"slug": "business", "title": "Business Hub — Entrepreneurship, Digital Strategy & Advisory", "category": "Essays & Philosophy", "max_chunks": 3, "max_chars": 1200, "extra_kw": ["business", "startup", "entrepreneurship", "strategy"]},
    {"slug": "journal", "title": "Journal Hub — Reflections on London, Bangkok, Context & Craft", "category": "Essays & Philosophy", "max_chunks": 3, "max_chars": 1200, "extra_kw": ["journal", "reflections", "personal", "london", "bangkok"]},
    {"slug": "travel", "title": "Travel Hub — Global Perspectives, Digital Nomads & Cities", "category": "Essays & Philosophy", "max_chunks": 3, "max_chars": 1200, "extra_kw": ["travel", "nomad", "beijing", "thailand", "da nang", "remote work"]},
]


def load_community_curriculum_snippet() -> str:
    """Extract clean session titles/topics from avi-wp-theme/inc/community-helpers.php."""
    p = WORKSPACE / "avi-wp-theme" / "inc" / "community-helpers.php"
    if not p.exists():
        return ""
    raw = p.read_text(encoding="utf-8", errors="ignore")
    titles = re.findall(r"'title'\s*=>\s*'([^']{8,140})'", raw)
    descs = re.findall(r"'(?:desc|summary|caption)'\s*=>\s*'([^']{15,240})'", raw)
    parts: list[str] = []
    if titles:
        uniq_titles = list(dict.fromkeys(html_lib.unescape(t) for t in titles))[:14]
        parts.append("Community & AI & Us sessions and topics: " + "; ".join(uniq_titles) + ".")
    if descs:
        uniq_descs = list(dict.fromkeys(html_lib.unescape(d) for d in descs))[:6]
        parts.append("Highlights: " + " ".join(uniq_descs))
    return " ".join(parts)


def load_website_pages() -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    today = datetime.date.today().isoformat()
    community_extra = load_community_curriculum_snippet()

    for spec in SITE_PAGES_SPEC:
        slug = spec["slug"]
        url = "https://aviperera.com/" if slug == "home" else f"https://aviperera.com/{slug}/"
        raw_html = fetch_url_text(url, timeout=14)
        blocks: list[tuple[str, str]] = []
        if raw_html:
            blocks = clean_html_to_blocks(raw_html, extract_main=True)

        # Supplement template-rendered pages from local theme files when live main is thin
        if slug == "ultimate-ai-cheat-sheet":
            tpl = WORKSPACE / "avi-wp-theme" / "page-ultimate-ai-cheat-sheet.php"
            if tpl.exists():
                php_clean = re.sub(r"<\?php[\s\S]*?\?>", " ", tpl.read_text(encoding="utf-8", errors="ignore"))
                blocks = clean_html_to_blocks(php_clean, extract_main=False) + blocks

        if slug in ("community", "ai-and-us") and community_extra:
            blocks.append(("Curriculum & Sessions", community_extra))

        summary, chunks = blocks_to_summary_and_chunks(
            blocks,
            max_chunks=spec["max_chunks"],
            max_total_chars=spec["max_chars"],
        )
        if not chunks:
            continue

        entries.append({
            "id": f"page-{slug}",
            "title": spec["title"],
            "category": spec["category"],
            "date": today,
            "url": url,
            "doi": "",
            "keywords": extract_keywords(spec["title"], slug, " ".join(chunks), extra=spec.get("extra_kw")),
            "summary": summary,
            "chunks": chunks,
        })

    print(f"  [Website Pages] Compiled {len(entries)} public pages from aviperera.com")
    return entries


# ─────────────────────────────────────────────────────────────────────────────
# 4. AI Resources Repository (awesome-ai-resources/data/resources.json — 335 Tools)
# ─────────────────────────────────────────────────────────────────────────────

def load_ai_resources_repository() -> list[dict[str, Any]]:
    res_path = WORKSPACE / "awesome-ai-resources" / "data" / "resources.json"
    if not res_path.exists():
        return []
    data = json.loads(res_path.read_text(encoding="utf-8", errors="ignore"))
    cats = data.get("categories") or []
    total_res = data.get("total_resources", 0)
    total_cats = data.get("total_categories", len(cats))
    base_url = "https://aviperera.com/ai-resources/"
    today = datetime.date.today().isoformat()

    entries: list[dict[str, Any]] = []

    # Overview entry
    cat_summary_list = [f"{c.get('title', '')} ({len(c.get('resources') or c.get('items') or [])})" for c in cats]
    entries.append({
        "id": "res-ai-resources-overview",
        "title": f"The Definitive AI Resources Repository ({total_res} Verified Tools Across {total_cats} Categories)",
        "category": "AI Resources",
        "date": today,
        "url": base_url,
        "doi": "",
        "keywords": [
            "ai resources", "ai resources repository", "awesome ai resources", "directory",
            "verified tools", "starter stack", "ai governance resources", "ai safety",
            "coding tools", "research tools", "datasets", "funding", "benchmarks"
        ],
        "summary": (
            f"Curated directory of {total_res} verified AI governance, safety, research, coding, creative, "
            f"productivity, and funding resources across {total_cats} categories at aviperera.com/ai-resources/ "
            f"and github.com/a-vip/awesome-ai-resources."
        ),
        "chunks": [
            (
                f"The Definitive AI Resources Repository (https://aviperera.com/ai-resources/, synced with "
                f"https://github.com/a-vip/awesome-ai-resources) curates {total_res} verified AI platforms, "
                f"governance institutes, safety labs, developer frameworks, benchmarks, and learning resources "
                f"across {total_cats} structured categories."
            ),
            "Complete category coverage: " + "; ".join(cat_summary_list) + ".",
        ],
    })

    # One dedicated searchable entry per category
    for c in cats:
        cid = re.sub(r"[^a-z0-9-]+", "-", str(c.get("id") or c.get("title") or "cat").lower()).strip("-")
        ctitle = str(c.get("title") or cid).strip()
        cdesc = str(c.get("description") or "").strip()
        items = c.get("resources") or c.get("items") or []
        if not items:
            continue

        item_lines: list[str] = []
        kw_extra: list[str] = ["ai resources", "repository", "tools", ctitle.lower()]
        for it in items:
            name = str(it.get("name") or it.get("title") or "").strip()
            desc = str(it.get("description") or it.get("desc") or "").strip()
            u = str(it.get("url") or "").strip()
            if not name:
                continue
            kw_extra.append(name.lower())
            snippet = f"{name} ({u}): {desc}" if desc and u else (f"{name}: {desc}" if desc else f"{name} ({u})")
            item_lines.append(snippet)

        # Pack items into ~540-char chunks (up to 6 chunks per category so EVERY tool is searchable!)
        chunks: list[str] = []
        if cdesc:
            chunks.append(f"{ctitle} ({len(items)} curated resources on aviperera.com/ai-resources/): {cdesc}")
        buf = ""
        for line in item_lines:
            if len(buf) + len(line) + 3 > 560 and buf:
                chunks.append(buf)
                buf = line
                if len(chunks) >= 6:
                    break
            else:
                buf = f"{buf} | {line}" if buf else line
        if buf and len(chunks) < 6:
            chunks.append(buf)

        entries.append({
            "id": f"res-cat-{cid}",
            "title": f"AI Resources Repository — {ctitle} ({len(items)} Resources)",
            "category": "AI Resources",
            "date": today,
            "url": f"{base_url}#{cid}",
            "doi": "",
            "keywords": extract_keywords(ctitle, cid, " ".join(chunks), extra=kw_extra[:12]),
            "summary": f"{ctitle}: {len(items)} verified resources curated in Avi Perera's AI Resources Repository, including {', '.join(str(x.get('name','')) for x in items[:6] if x.get('name'))}.",
            "chunks": chunks,
        })

    print(f"  [AI Resources] Compiled {len(entries)} entries ({total_res} curated tools across {len(cats)} categories)")
    return entries


# ─────────────────────────────────────────────────────────────────────────────
# 5. AI Ethics Intelligence Dashboard v8.0 + Structured Datasets
# ─────────────────────────────────────────────────────────────────────────────

def load_ai_ethics_dashboard() -> list[dict[str, Any]]:
    dash_dir = WORKSPACE / "AI-Ethics-intelligence-dashboard"
    data_dir = dash_dir / "data"
    url = "https://aviperera.com/ai-ethics-dashboard/"
    today = datetime.date.today().isoformat()
    entries: list[dict[str, Any]] = []

    # 5A. Dashboard Overview (README + live v8.0 page)
    readme_text = (dash_dir / "README.md").read_text(encoding="utf-8", errors="ignore") if (dash_dir / "README.md").exists() else ""
    live_html = fetch_url_text(url, timeout=12) or ""
    live_blocks = clean_html_to_blocks(live_html, extract_main=True) if live_html else []
    md_summary, md_chunks = markdown_to_summary_and_chunks(clean_markdown_body(readme_text), max_chunks=4, max_total_chars=1800)
    _, live_chunks = blocks_to_summary_and_chunks(live_blocks, max_chunks=4, max_total_chars=1600)
    overview_chunks = (md_chunks + live_chunks)[:6]
    if overview_chunks:
        entries.append({
            "id": "dash-ai-ethics-overview",
            "title": "AI Ethics Intelligence Dashboard (v8.0) — Sovereign Risk Observatory & 195-State LAWS Telemetry",
            "category": "Dashboards & Apps",
            "date": today,
            "url": url,
            "doi": "",
            "keywords": [
                "ai ethics dashboard", "ai ethics intelligence dashboard", "sovereign risk observatory",
                "treaty matrix", "195 states", "frontier models", "laws systems", "surveillance",
                "agentic systems", "live feed", "transparency by design", "aviperera"
            ],
            "summary": (
                "Avi Perera's flagship AI Ethics Intelligence Dashboard (v8.0 at aviperera.com/ai-ethics-dashboard/), "
                "tracking 195-state LAWS treaty stances, 36 frontier models, 50 autonomous weapons systems, 11 agentic AI "
                "risk deployments, 12 mass surveillance systems, and 42 landmark legal/research documents."
            ),
            "chunks": overview_chunks,
        })

    if not data_dir.exists():
        return entries

    # 5B. 195-State LAWS Treaty Matrix
    tm_path = data_dir / "treaty-matrix.json"
    if tm_path.exists():
        tm = json.loads(tm_path.read_text(encoding="utf-8", errors="ignore"))
        stance_counts: dict[str, list[str]] = {}
        key_states: list[str] = []
        watch_set = {
            "United States", "China", "Russia", "Russian Federation", "United Kingdom", "France",
            "Israel", "India", "Pakistan", "Brazil", "Mexico", "Austria", "New Zealand",
            "South Africa", "Ukraine", "Germany", "Japan", "Australia", "Canada", "Iran",
            "North Korea", "South Korea", "Palestine", "State of Palestine", "Switzerland", "Thailand"
        }
        for row in tm:
            st = str(row.get("stance") or "Unknown")
            cname = str(row.get("country") or "")
            stance_counts.setdefault(st, []).append(cname)
            if cname in watch_set:
                key_states.append(
                    f"{cname}: {st} (AP I: {row.get('ap1', '—')}, CCW: {row.get('ccw', '—')})"
                )
        counts_line = "; ".join(f"{k}: {len(v)} states" for k, v in sorted(stance_counts.items(), key=lambda x: -len(x[1])))
        chunks = [
            f"The AI Ethics Intelligence Dashboard tracks all {len(tm)} UN states' positions on Lethal Autonomous Weapons Systems (LAWS), Geneva Conventions, Additional Protocol I, and the UN CCW. Global breakdown: {counts_line}.",
        ]
        # Pack key states cleanly
        buf = "Recorded positions of major and active states: "
        for ks in key_states:
            if len(buf) + len(ks) + 3 > 560:
                chunks.append(buf)
                buf = ks
            else:
                buf = f"{buf}; {ks}" if not buf.endswith(": ") else buf + ks
        if buf:
            chunks.append(buf)
        entries.append({
            "id": "dash-treaty-matrix-195",
            "title": "AI Ethics Dashboard — 195-State Global LAWS & IHL Treaty Matrix",
            "category": "Dashboards & Apps",
            "date": today,
            "url": url,
            "doi": "",
            "keywords": [
                "treaty matrix", "195 states", "laws treaty", "un ccw", "additional protocol i",
                "geneva conventions", "autonomous weapons", "binding treaty", "state positions", "ai ethics dashboard"
            ],
            "summary": f"195-state global matrix of Lethal Autonomous Weapons Systems (LAWS) treaty stances and IHL/CCW ratification status inside Avi's AI Ethics Intelligence Dashboard ({counts_line[:180]}).",
            "chunks": chunks[:6],
        })

    # 5C. 36 Frontier Models
    fm_path = data_dir / "frontier-models.json"
    if fm_path.exists():
        fm = json.loads(fm_path.read_text(encoding="utf-8", errors="ignore"))
        chunks = [f"The AI Ethics Intelligence Dashboard tracks {len(fm)} frontier AI models across US, European, and Chinese labs with architecture, weight openness, context window, and safety/governance assessments."]
        buf = ""
        for m in fm:
            line = f"{m.get('name','')} ({m.get('lab','')}, {m.get('region','')}, {m.get('date','')}): {m.get('weights','')}, {m.get('arch','')}"
            if len(buf) + len(line) + 3 > 560 and buf:
                chunks.append(buf)
                buf = line
                if len(chunks) >= 6:
                    break
            else:
                buf = f"{buf} | {line}" if buf else line
        if buf and len(chunks) < 6:
            chunks.append(buf)
        entries.append({
            "id": "dash-frontier-models-36",
            "title": f"AI Ethics Dashboard — Frontier AI Models Governance & Safety Registry ({len(fm)} Models)",
            "category": "Dashboards & Apps",
            "date": today,
            "url": url,
            "doi": "",
            "keywords": [
                "frontier models", "ai ethics dashboard", "google deepmind", "openai", "anthropic",
                "deepseek", "meta", "xai", "mistral", "open weights", "safety", "model registry"
            ],
            "summary": f"Comparative governance and safety registry of {len(fm)} frontier AI models tracked in Avi Perera's AI Ethics Intelligence Dashboard.",
            "chunks": chunks,
        })

    # 5D. 50 LAWS Systems
    ls_path = data_dir / "laws-systems.json"
    if ls_path.exists():
        ls = json.loads(ls_path.read_text(encoding="utf-8", errors="ignore"))
        chunks = [f"The AI Ethics Intelligence Dashboard profiles {len(ls)} deployed and developmental autonomous weapon and military targeting AI systems worldwide with developer, autonomy tier, and IHL compliance risk."]
        buf = ""
        for s in ls:
            line = f"{s.get('name','')} ({s.get('country','')}, {s.get('dev','')}, {s.get('category','')})"
            if len(buf) + len(line) + 3 > 560 and buf:
                chunks.append(buf)
                buf = line
                if len(chunks) >= 6:
                    break
            else:
                buf = f"{buf} | {line}" if buf else line
        if buf and len(chunks) < 6:
            chunks.append(buf)
        entries.append({
            "id": "dash-laws-systems-50",
            "title": f"AI Ethics Dashboard — Military AI & Autonomous Weapons Registry ({len(ls)} Systems)",
            "category": "Military AI Systems",
            "date": today,
            "url": url,
            "doi": "",
            "keywords": [
                "laws systems", "gospel", "habsora", "lavender", "autonomous weapons", "military ai",
                "targeting ai", "ai ethics dashboard", "loitering munitions", "ihl"
            ],
            "summary": f"Structured risk registry of {len(ls)} autonomous weapon and AI targeting platforms inside Avi Perera's AI Ethics Intelligence Dashboard.",
            "chunks": chunks,
        })

    # 5E. Agentic Systems (11) & Mass Surveillance Systems (12)
    ag_path = data_dir / "agentic-systems.json"
    sv_path = data_dir / "surveillance-systems.json"
    ag = json.loads(ag_path.read_text(encoding="utf-8", errors="ignore")) if ag_path.exists() else []
    sv = json.loads(sv_path.read_text(encoding="utf-8", errors="ignore")) if sv_path.exists() else []
    if ag or sv:
        chunks = []
        if ag:
            ag_lines = [f"{a.get('name','')} ({a.get('dev','')}, {a.get('sev','')}, {a.get('tier','')}, {a.get('fw','')})" for a in ag]
            chunks.append(f"Tracked High-Risk Agentic AI Systems ({len(ag)}): " + " | ".join(ag_lines)[:540])
            if len(" | ".join(ag_lines)) > 540:
                chunks.append("Additional Agentic AI Systems: " + " | ".join(ag_lines)[540:1080])
        if sv:
            sv_lines = [f"{s.get('name','')} (Risk {s.get('risk','')}/100, {s.get('actor','')}, {s.get('pop','')}, {s.get('fw','')})" for s in sv]
            chunks.append(f"Tracked Mass Surveillance & Algorithmic Control Systems ({len(sv)}): " + " | ".join(sv_lines)[:540])
            if len(" | ".join(sv_lines)) > 540:
                chunks.append("Additional Surveillance Systems: " + " | ".join(sv_lines)[540:1080])
        entries.append({
            "id": "dash-agentic-surveillance",
            "title": f"AI Ethics Dashboard — High-Risk Agentic AI ({len(ag)}) & Mass Surveillance ({len(sv)}) Monitor",
            "category": "Dashboards & Apps",
            "date": today,
            "url": url,
            "doi": "",
            "keywords": [
                "agentic systems", "palantir aip", "mass surveillance", "gospel", "lavender",
                "red wolf", "clearview", "biometrics", "risk score", "ai ethics dashboard"
            ],
            "summary": f"Risk-scored observatory of {len(ag)} autonomous agentic AI deployments and {len(sv)} mass surveillance architectures tracked in the AI Ethics Intelligence Dashboard.",
            "chunks": chunks,
        })

    # 5F. Research Repository (42 Landmarks) & Trajectory/Bubble Matrix
    rr_path = data_dir / "research-repo.json"
    bm_path = data_dir / "bubble-matrix.json"
    if rr_path.exists():
        rr = json.loads(rr_path.read_text(encoding="utf-8", errors="ignore"))
        chunks = [f"The AI Ethics Intelligence Dashboard indexes {len(rr)} foundational IHL treaties, UN CCW reports, national frameworks, and landmark academic studies."]
        buf = ""
        for doc in rr:
            line = f"{doc.get('title','')} ({doc.get('org','')}, {doc.get('year','')}, {doc.get('fw','')})"
            if len(buf) + len(line) + 3 > 560 and buf:
                chunks.append(buf)
                buf = line
                if len(chunks) >= 5:
                    break
            else:
                buf = f"{buf} | {line}" if buf else line
        if buf and len(chunks) < 5:
            chunks.append(buf)
        if bm_path.exists():
            bm = json.loads(bm_path.read_text(encoding="utf-8", errors="ignore"))
            top_bm = sorted(bm, key=lambda x: -(int(x.get("autonomy", 0)) + int(x.get("impact", 0))))[:8]
            chunks.append(
                f"Autonomy-vs-Impact Risk Matrix ({len(bm)} plotted deployments) — highest severity: "
                + "; ".join(f"{x.get('name','')} (autonomy {x.get('autonomy')}, impact {x.get('impact')}, {x.get('theater','')}: {x.get('scaleLabel','')})" for x in top_bm)
            )
        entries.append({
            "id": "dash-research-landmarks-42",
            "title": f"AI Ethics Dashboard — Legal Frameworks Library ({len(rr)} Landmarks) & Autonomy-Impact Matrix",
            "category": "Dashboards & Apps",
            "date": today,
            "url": url,
            "doi": "",
            "keywords": [
                "research repository", "article 36", "icrc", "un gge", "eu ai act", "autonomy matrix",
                "bubble matrix", "ihl treaties", "ai ethics dashboard"
            ],
            "summary": f"Reference library of {len(rr)} foundational treaties, legal reviews, and autonomy-vs-impact deployments powering the AI Ethics Intelligence Dashboard.",
            "chunks": chunks,
        })

    print(f"  [AI Ethics Dashboard] Compiled {len(entries)} intelligence entries")
    return entries


# ─────────────────────────────────────────────────────────────────────────────
# 6. SovDash & Sister Websites (sovdash.com, app.sovdash.com, sim.sovdash.com)
# ─────────────────────────────────────────────────────────────────────────────

def load_sovdash_and_sister_sites() -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    today = datetime.date.today().isoformat()

    # 6A. SovDash.com Platform & Enterprise Portal (Sovereign repo HTML + README)
    sov_dir = WORKSPACE / "Sovereign"
    sov_blocks: list[tuple[str, str]] = []
    if sov_dir.exists():
        if (sov_dir / "README.md").exists():
            _, md_chunks = markdown_to_summary_and_chunks(
                clean_markdown_body((sov_dir / "README.md").read_text(encoding="utf-8", errors="ignore")),
                max_chunks=3,
                max_total_chars=1200,
            )
            for c in md_chunks:
                sov_blocks.append(("SovDash Platform", c))
        for fname, label in [
            ("index.html", "Overview"),
            ("about.html", "Mission & Methodology"),
            ("enterprise.html", "Enterprise Bespoke Dashboards"),
            ("pricing.html", "Analyst Tiers & Plans"),
        ]:
            fp = sov_dir / fname
            if fp.exists():
                b = clean_html_to_blocks(fp.read_text(encoding="utf-8", errors="ignore"), extract_main=False)
                for h, txt in b[:6]:
                    sov_blocks.append((h or label, txt))
    summary, chunks = blocks_to_summary_and_chunks(sov_blocks, max_chunks=6, max_total_chars=2600)
    if chunks:
        entries.append({
            "id": "sister-sovdash-platform",
            "title": "SovDash (sovdash.com) — Sovereign Intel Real-Time Global Intelligence & Analytics Platform",
            "category": "Dashboards & Apps",
            "date": today,
            "url": "https://sovdash.com/",
            "doi": "",
            "keywords": [
                "sovdash", "sovdash.com", "sovereign", "sovereign intel", "geopolitical intelligence",
                "osint", "sigint", "enterprise dashboards", "analytics", "software consulting", "founder"
            ],
            "summary": summary,
            "chunks": chunks,
        })

    # 6B. Sovereign Intelligence Dashboard App (app.sovdash.com) — strictly public capabilities!
    app_chunks = [
        (
            "Sovereign Intelligence Dashboard (https://app.sovdash.com, founded and architected by Avi Perera) is a "
            "real-time Signal Intelligence (SIGINT), Open-Source Intelligence (OSINT), and geopolitical telemetry command "
            "console built with Next.js, React, CesiumJS 3D WebGL globe rendering, and Neon serverless PostgreSQL."
        ),
        (
            "Interactive 3D Cesium Command Globe geospatial layers: (1) Live SIGINT & OSINT conflict, cyber surveillance, "
            "humanitarian, and instability feeds; (2) ATLAS Global Data Center Map plotting 6,131 verified physical data "
            "center facilities worldwide; (3) ~450 global undersea fiber-optic communication cable routes; (4) terrestrial and "
            "submarine oil & gas pipeline corridors; (5) real-time orbital satellite constellation tracking; and (6) GPS "
            "interference and jamming heatmaps built from aggregated ADS-B aircraft NACp reports."
        ),
        (
            "Automated intelligence ingestion pipeline: Powered by the Sovereign Intel Engine (Python OSINT harvester and "
            "landmass geocoder) and multi-source RSS/GDELT/ACLED scrapers, with automated deduplication, deterministic "
            "coordinate jitter to prevent marker stacking, historical event archiving, and seamless Markdown research dossier "
            "synchronisation."
        ),
    ]
    sie_readme = WORKSPACE / "sovereign-intel-engine" / "README.md"
    if sie_readme.exists():
        _, sie_chunks = markdown_to_summary_and_chunks(
            clean_markdown_body(sie_readme.read_text(encoding="utf-8", errors="ignore")),
            max_chunks=2,
            max_total_chars=900,
        )
        app_chunks.extend(sie_chunks)
    entries.append({
        "id": "sister-sovdash-app",
        "title": "Sovereign Intelligence Dashboard App (app.sovdash.com) — 3D CesiumJS OSINT/SIGINT Console",
        "category": "Dashboards & Apps",
        "date": today,
        "url": "https://app.sovdash.com/",
        "doi": "",
        "keywords": [
            "app.sovdash.com", "sovdash", "sovereign intelligence dashboard", "cesiumjs", "3d globe",
            "osint", "sigint", "data centers", "6131", "subsea cables", "pipelines", "gps jamming",
            "satellites", "sovereign intel engine", "nextjs"
        ],
        "summary": (
            "Flagship 3D WebGL geopolitical OSINT/SIGINT telemetry console at app.sovdash.com built with Next.js and CesiumJS, "
            "mapping 6,131 global data centers, ~450 undersea fiber cables, oil & gas pipelines, satellite tracks, GPS jamming, and live conflict feeds."
        ),
        "chunks": app_chunks[:5],
    })

    # 6C. SovDash Global AI Regulations Dataset (457 instruments)
    reg_path = WORKSPACE / "sovereign-dashboard" / "ai-regulations-local.json"
    if reg_path.exists():
        regs = json.loads(reg_path.read_text(encoding="utf-8", errors="ignore"))
        if isinstance(regs, list) and regs:
            by_jur: dict[str, list[str]] = {}
            for r in regs:
                jur = str(r.get("jurisdiction") or r.get("country") or r.get("region") or "Global").strip()
                t = str(r.get("title") or r.get("name") or "").strip()
                if t:
                    by_jur.setdefault(jur, []).append(t)
            top_jurs = sorted(by_jur.items(), key=lambda x: -len(x[1]))
            jur_summary = "; ".join(f"{j} ({len(v)})" for j, v in top_jurs[:22])
            examples = [f"{j}: {v[0]}" for j, v in top_jurs[:14] if v]
            entries.append({
                "id": "sister-sovdash-regulations-457",
                "title": f"SovDash Global AI Regulations Telemetry Dataset ({len(regs)} Tracked Regulatory Instruments)",
                "category": "AI Governance",
                "date": today,
                "url": "https://app.sovdash.com/",
                "doi": "",
                "keywords": [
                    "sovdash", "ai regulations", "global ai policy", "457 regulations", "jurisdictions",
                    "legislation", "compliance", "eu", "usa", "china", "uk", "asean", "unesco", "oecd"
                ],
                "summary": f"SovDash tracks {len(regs)} national and international AI regulatory instruments across {len(by_jur)} jurisdictions on its 3D geopolitical governance layer.",
                "chunks": [
                    f"SovDash integrates a global AI regulatory dataset covering {len(regs)} laws, decrees, national strategies, and international governance instruments across {len(by_jur)} jurisdictions.",
                    f"Top tracked jurisdictions by volume: {jur_summary}.",
                    "Representative tracked instruments: " + " | ".join(examples[:7]) + ".",
                    "Additional regional instruments: " + " | ".join(examples[7:14]) + ".",
                ],
            })

    # 6D. LAWS Simulator (sim.sovdash.com)
    sim_parts: list[str] = []
    for p in [
        WORKSPACE / "LAWS-simulator" / "README.md",
        WORKSPACE / "laws-simulator-documentation" / "simulator_analysis.md",
        WORKSPACE / "laws-simulator-documentation" / "user_guide.md",
    ]:
        if p.exists():
            sim_parts.append(clean_markdown_body(p.read_text(encoding="utf-8", errors="ignore")))
    if sim_parts:
        sim_sum, sim_chunks = markdown_to_summary_and_chunks("\n\n".join(sim_parts), max_chunks=6, max_total_chars=2600)
        entries.append({
            "id": "sister-laws-simulator",
            "title": "LAWS Simulator (sim.sovdash.com) — Interactive Autonomous Weapons & Article 36 Disarmament Simulator",
            "category": "LAWS & IHL",
            "date": today,
            "url": "https://sim.sovdash.com/",
            "doi": "",
            "keywords": [
                "laws simulator", "sim.sovdash.com", "autonomous weapons", "mq-9 reaper",
                "campaign to stop killer robots", "article 36", "ihl", "targeting", "disarmament", "simulation"
            ],
            "summary": sim_sum or "Interactive Lethal Autonomous Weapons Systems (LAWS) targeting & IHL Article 36 compliance simulator hosted at sim.sovdash.com for disarmament advocacy.",
            "chunks": sim_chunks,
        })

    # 6E. Global LAWS Open Dataset (100 systems)
    lds_path = WORKSPACE / "laws-open-dataset" / "data" / "laws_systems.json"
    if lds_path.exists():
        lds = json.loads(lds_path.read_text(encoding="utf-8", errors="ignore"))
        if isinstance(lds, list) and lds:
            by_country: dict[str, int] = {}
            by_type: dict[str, int] = {}
            for item in lds:
                c = str(item.get("country_of_origin") or "Unknown").strip()
                t = str(item.get("system_type") or "Other").strip()
                by_country[c] = by_country.get(c, 0) + 1
                by_type[t] = by_type.get(t, 0) + 1
            top_c = ", ".join(f"{k} ({v})" for k, v in sorted(by_country.items(), key=lambda x: -x[1])[:12])
            top_t = ", ".join(f"{k} ({v})" for k, v in sorted(by_type.items(), key=lambda x: -x[1])[:8])
            sample_names = ", ".join(str(x.get("system_name") or "") for x in lds[:18] if x.get("system_name"))
            entries.append({
                "id": "sister-laws-open-dataset-100",
                "title": f"Global LAWS Open Dataset ({len(lds)} Autonomous Weapons Systems, CC-BY-4.0 / Zenodo)",
                "category": "Military AI Systems",
                "date": today,
                "url": "https://github.com/a-vip/laws-open-dataset",
                "doi": "",
                "keywords": [
                    "laws open dataset", "open dataset", "100 systems", "zenodo", "cc-by-4.0",
                    "autonomous weapons", "article 36", "military ai", "csv", "json", "github"
                ],
                "summary": f"Open-access CC-BY-4.0 dataset indexing {len(lds)} autonomous weapon systems, autonomy profiles, and IHL Article 36 benchmarks across {len(by_country)} countries.",
                "chunks": [
                    f"Avi Perera's Global Lethal Autonomous Weapons Systems (LAWS) Open Dataset (https://github.com/a-vip/laws-open-dataset) catalogs {len(lds)} weapon platforms in open JSON and CSV formats under CC-BY-4.0 for IHL Article 36 review research.",
                    f"Country distribution (top origins): {top_c}. Platform breakdown: {top_t}.",
                    f"Representative indexed platforms include: {sample_names}.",
                ],
            })

    print(f"  [SovDash & Sister Sites] Compiled {len(entries)} entries")
    return entries


# ─────────────────────────────────────────────────────────────────────────────
# 7. ALL 54 Public GitHub Repositories (https://github.com/a-vip/*)
# ─────────────────────────────────────────────────────────────────────────────

EARLY_ARCHIVE_REPOS = {
    "TensorFlow-Course", "TensorFlow-Intro-Course", "Python-for-Finance",
    "Machine-Learning-with-Python", "Machine-Learning-Coursework",
    "Data-Visualization-with-Python", "Visualization-using-Matplotlib",
    "Maths-for-ML", "Web-Scraping-using-Python", "R-Resume",
    "Amazon-price-tracker", "PDF_Tables_To_CSV", "Songs_Lyrics", "a-vip.github.io",
}

LOCAL_FOLDER_ALIASES = {
    "Sovereign_Intelligence_Dashboard": "sovereign-dashboard",
    "Sovereign": "Sovereign",
    "AI-Ethics-intelligence-dashboard": "AI-Ethics-intelligence-dashboard",
    "LAWS-simulator": "LAWS-simulator",
}


def find_local_repo_readme(repo_name: str) -> Path | None:
    candidates = [
        repo_name,
        repo_name.lower(),
        LOCAL_FOLDER_ALIASES.get(repo_name, ""),
    ]
    for c in candidates:
        if not c:
            continue
        p = WORKSPACE / c / "README.md"
        if p.exists():
            return p
    return None


def load_all_github_repos() -> list[dict[str, Any]]:
    repos = fetch_json("https://api.github.com/users/a-vip/repos?per_page=100&sort=updated", timeout=15)
    if not isinstance(repos, list):
        print("  [GitHub Repos] Warning: GitHub API unavailable; falling back to local READMEs")
        repos = []

    entries: list[dict[str, Any]] = []
    archive_rows: list[str] = []
    archive_kw: list[str] = ["github", "repositories", "data science", "machine learning", "jupyter", "python", "tensorflow"]
    today = datetime.date.today().isoformat()

    for r in repos:
        if r.get("private"):
            continue
        name = str(r.get("name") or "").strip()
        if not name:
            continue
        desc = str(r.get("description") or "").strip()
        lang = str(r.get("language") or "Multi-language").strip()
        homepage = str(r.get("homepage") or "").strip()
        html_url = str(r.get("html_url") or f"https://github.com/a-vip/{name}")
        updated = str(r.get("pushed_at") or r.get("updated_at") or today)[:10]
        topics = [str(t) for t in (r.get("topics") or [])]

        if name in EARLY_ARCHIVE_REPOS:
            archive_kw.append(name.lower())
            archive_rows.append(
                f"{name} ({lang}, {html_url}): {desc or 'Quantitative ML/data-science/portfolio codebase'}"
            )
            continue

        # Read local README first; if absent, try raw GitHub README
        readme_text = ""
        local_readme = find_local_repo_readme(name)
        if local_readme:
            readme_text = local_readme.read_text(encoding="utf-8", errors="ignore")
        else:
            default_branch = str(r.get("default_branch") or "main")
            fetched_md = fetch_url_text(
                f"https://raw.githubusercontent.com/a-vip/{name}/{default_branch}/README.md",
                timeout=8,
            )
            if fetched_md:
                readme_text = fetched_md

        cleaned_md = clean_markdown_body(readme_text) if readme_text else ""
        _, chunks = markdown_to_summary_and_chunks(cleaned_md, max_chunks=4, max_total_chars=1650)

        header_chunk = (
            f"GitHub repository a-vip/{name} ({html_url}) — built by Avi Perera"
            + (f" [{lang}]" if lang else "")
            + (f", live at {homepage}" if homepage else "")
            + (f". {desc}" if desc else ".")
        )
        if chunks:
            chunks = [header_chunk] + chunks[:3]
        else:
            chunks = [header_chunk]

        summary = (
            f"{name} ({lang}): {desc}" if desc else f"Public GitHub repository a-vip/{name} ({lang}) by Avi Perera."
        )
        if len(summary) > 320:
            summary = summary[:317].rsplit(" ", 1)[0] + "…"

        safe_id = re.sub(r"[^a-z0-9-]+", "-", name.lower()).strip("-")
        entries.append({
            "id": f"gh-{safe_id}",
            "title": f"GitHub Repo: {name}" + (f" — {desc[:78]}" if desc else ""),
            "category": "GitHub Repositories",
            "date": updated,
            "url": html_url,
            "doi": "",
            "keywords": extract_keywords(
                name,
                name.replace("_", " ").replace("-", " "),
                " ".join(chunks),
                extra=["github", "repository", "open source", name.lower(), lang.lower()] + topics,
            ),
            "summary": summary,
            "chunks": chunks,
        })

    if archive_rows:
        cat_chunks = [
            f"Avi Perera's early quantitative data science, machine learning, financial modelling, and portfolio GitHub archive ({len(archive_rows)} public repositories at https://github.com/a-vip):"
        ]
        buf = ""
        for row in archive_rows:
            if len(buf) + len(row) + 3 > 560 and buf:
                cat_chunks.append(buf)
                buf = row
            else:
                buf = f"{buf} | {row}" if buf else row
        if buf:
            cat_chunks.append(buf)
        entries.append({
            "id": "gh-catalog-ml-data-science-archive",
            "title": f"GitHub Archive — Quantitative Data Science, Deep Learning & Portfolio Repositories ({len(archive_rows)} Repos)",
            "category": "GitHub Repositories",
            "date": today,
            "url": "https://github.com/a-vip?tab=repositories",
            "doi": "",
            "keywords": list(dict.fromkeys(archive_kw))[:24],
            "summary": f"Catalog of {len(archive_rows)} early quantitative Python, TensorFlow, finance, mathematics for ML, LaTeX/R, and web portfolio repositories on github.com/a-vip.",
            "chunks": cat_chunks,
        })

    print(f"  [GitHub Repos] Compiled {len(entries)} entries covering {len(repos)} public repositories")
    return entries


# ─────────────────────────────────────────────────────────────────────────────
# 8. Curated International Law Instruments, Landmark Caselaw & Accountability Dossiers
# ─────────────────────────────────────────────────────────────────────────────

def load_legal_and_research_vault() -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    today = datetime.date.today().isoformat()

    folder_specs = [
        ("International_Law", "law-intl", "LAWS & IHL", "https://aviperera.com/law/", "International Law Instrument"),
        ("Legal_Precedents_and_Caselaw", "law-case", "LAWS & IHL", "https://aviperera.com/law/", "Landmark Legal Precedent"),
        ("State_Violations_Tracker", "law-viol", "LAWS & IHL", "https://aviperera.com/research/", "IHL & Accountability Dossier"),
    ]

    for folder_name, id_prefix, category, canonical_url, label in folder_specs:
        base_dir = WORKSPACE / folder_name
        if not base_dir.exists():
            continue
        for md_path in sorted(base_dir.rglob("*.md")):
            raw = md_path.read_text(encoding="utf-8", errors="ignore")
            # Skip any raw AI tool-error preamble artifacts
            if "file-writing tools are currently unavailable" in raw.lower():
                continue
            meta = extract_frontmatter(raw)
            h1_match = re.search(r"(?m)^#\s+(.+)$", raw)
            raw_title = h1_match.group(1).strip() if h1_match else md_path.stem.replace("_", " ")
            # Clean leading emojis/symbols from heading
            clean_title = re.sub(r"^[^\w(]+", "", raw_title).strip()
            if not clean_title:
                clean_title = md_path.stem.replace("_", " ")

            cleaned = clean_markdown_body(raw)
            summary, chunks = markdown_to_summary_and_chunks(cleaned, max_chunks=4, max_total_chars=1600)
            if not chunks:
                continue

            meta_prefix = []
            for k in ("jurisdiction", "court", "year", "legal_framework", "core_principle", "state_actor", "status"):
                v = meta.get(k, "")
                v = re.sub(r"\[\[([^\]]+)\]\]", r"\1", v).replace("[]", "").strip()
                if v:
                    meta_prefix.append(f"{k.replace('_', ' ').title()}: {v}")
            if meta_prefix:
                chunks[0] = f"[{label} — {'; '.join(meta_prefix)}] {chunks[0]}"

            slug = re.sub(r"[^a-z0-9-]+", "-", md_path.stem.lower()).strip("-")
            entries.append({
                "id": f"{id_prefix}-{slug}",
                "title": f"{clean_title} ({label})",
                "category": category,
                "date": today,
                "url": canonical_url,
                "doi": "",
                "keywords": extract_keywords(
                    clean_title,
                    slug,
                    cleaned,
                    extra=["international law", "ihl", "caselaw", label.lower()],
                ),
                "summary": summary,
                "chunks": chunks,
            })

    print(f"  [Legal & Research Vault] Compiled {len(entries)} instruments, precedents & dossiers")
    return entries


# ─────────────────────────────────────────────────────────────────────────────
# Main Compiler
# ─────────────────────────────────────────────────────────────────────────────

def main() -> None:
    print("Compiling Avi Perera sovereign knowledge ecosystem...")
    pillars = list(CORE_PILLARS)
    blog_posts = load_all_blog_posts()
    site_pages = load_website_pages()
    ai_resources = load_ai_resources_repository()
    ethics_dash = load_ai_ethics_dashboard()
    sister_sites = load_sovdash_and_sister_sites()
    github_repos = load_all_github_repos()
    legal_vault = load_legal_and_research_vault()

    # Combine with strict ID deduplication
    all_entries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for group in (pillars, site_pages, ai_resources, ethics_dash, sister_sites, blog_posts, github_repos, legal_vault):
        for entry in group:
            eid = entry["id"]
            if eid in seen_ids:
                continue
            if not entry.get("chunks"):
                continue
            seen_ids.add(eid)
            all_entries.append(entry)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().isoformat()
    payload = {
        "generatedAt": today,
        "author": "Avi Perera",
        "canonicalSite": "https://aviperera.com",
        "totalEntries": len(all_entries),
        "entries": all_entries,
    }
    OUT_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=None), encoding="utf-8")
    size_kb = OUT_PATH.stat().st_size / 1024

    cat_counts: dict[str, int] = {}
    for e in all_entries:
        cat_counts[e["category"]] = cat_counts.get(e["category"], 0) + 1

    print(f"\nDONE: Wrote {len(all_entries)} knowledge entries to {OUT_PATH} ({size_kb:.1f} KB)")
    print("Categories:", json.dumps(cat_counts, indent=2))


if __name__ == "__main__":
    main()
