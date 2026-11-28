import type { RetrievedSource, WebSource } from '../types/chat';

const PERSONAL_OR_SMALLTALK_RE =
  /^(?:where\s+(?:are\s+you|do\s+you\s+live|are\s+you\s+based|are\s+you\s+right\s+now)|how\s+are\s+you|what\s+are\s+you\s+(?:doing|up\s+to|working\s+on)|who\s+are\s+you|tell\s+me\s+about\s+yourself|what\s+do\s+you\s+do|how\s+old\s+are\s+you|what'?s\s+your\s+(?:name|email|contact|website|github)|are\s+you\s+(?:real|human|ai|avi|a\s+lawyer)|good\s+(?:morning|afternoon|evening|night)|hi\b|hello\b|hey\b|thanks?\b|thank\s+you\b)/i;

const TRIVIAL_GREETING_RE =
  /^(?:hi|hello|hey|hiya|yo|sup|good\s+(?:morning|afternoon|evening|night)|thanks|thank\s+you|cheers|ok|okay|cool|nice|test)[!.?\s]*$/i;

/**
 * Returns true when a prompt is a personal status/location/identity small-talk question
 * that should NOT trigger an "edge topic not yet covered in a full essay" content-gap banner.
 */
export function isPersonalOrConversationalQuery(query: string): boolean {
  const trimmed = query.trim();
  if (!trimmed) return true;
  if (TRIVIAL_GREETING_RE.test(trimmed)) return true;
  if (PERSONAL_OR_SMALLTALK_RE.test(trimmed) && trimmed.length <= 80) return true;
  if (trimmed.length < 24 && !/\b(?:ihl|laws|article\s*36|spinoza|sovdash|gdpr|treaty|eu\s+ai\s+act|ccw|unidir|mcp)\b/i.test(trimmed)) {
    return true;
  }
  return false;
}

function extractTopicPhrase(query: string): string {
  const cleaned = query
    .replace(/[?!.]+$/g, '')
    .replace(
      /^(?:what|how|why|where|when|who|which|can you|could you|please|tell me about|explain|describe|summarise|summarize|compare|discuss)\s+(?:is|are|was|were|do|does|did|would|should|can|could|the|your|my|a|an)?\s*/i,
      ''
    )
    .replace(/\s+/g, ' ')
    .trim();
  if (cleaned.length >= 4 && cleaned.length <= 52) {
    return cleaned;
  }
  if (cleaned.length > 52) {
    const cut = cleaned.slice(0, 48).replace(/\s+\S*$/, '').trim();
    if (cut.length >= 6) return cut;
  }
  return '';
}

function addUnique(list: string[], candidate: string, queryLower: string): void {
  const trimmed = candidate.trim();
  if (!trimmed) return;
  const lower = trimmed.toLowerCase();
  if (lower === queryLower || queryLower.includes(lower.slice(0, 28))) return;
  if (list.some((existing) => existing.toLowerCase() === lower)) return;
  list.push(trimmed);
}

/**
 * Generates 2 concise, genuinely relevant follow-up prompts grounded in BOTH
 * the visitor's actual question and Avi's actual answer (plus any cited sources).
 * Never falls back to mismatched debate boilerplate on personal, location, project, or factual turns.
 */
export function generateContextualFollowUps(params: {
  query: string;
  answerText: string;
  citedArchive?: RetrievedSource[];
  citedWeb?: WebSource[];
}): string[] {
  const query = (params.query || '').trim();
  const answer = (params.answerText || '').trim();
  const citedArchive = params.citedArchive ?? [];
  const citedWeb = params.citedWeb ?? [];

  if (!query || !answer || TRIVIAL_GREETING_RE.test(query)) {
    return [];
  }

  const qLower = query.toLowerCase();
  const aLower = answer.toLowerCase();
  const combined = `${qLower} ${aLower}`;
  const suggestions: string[] = [];

  // 1. Current location / Da Nang / Bangkok / travel / lifestyle
  if (
    /\bwhere\s+are\s+you\b|\bwhere\s+do\s+you\s+live\b|\bda\s*nang\b|\bbangkok\b|\bthailand\b|\bvietnam\b|\bdigital\s+nomad\b/.test(
      combined
    )
  ) {
    if (/\bai\s*(?:&|and)\s*us\b|\bcommunity\b|\breality\b/.test(aLower)) {
      addUnique(suggestions, 'What happens at the weekly AI & Us sessions in Da Nang?', qLower);
    }
    if (/\bopen[- ]source\b|\bprojects?\b|\bbuilding\b|\bsovdash\b/.test(aLower)) {
      addUnique(suggestions, 'Which open-source projects are you actively building right now?', qLower);
    }
    if (/\blondon\b|\bgeneva\b|\bbangkok\b|\bda\s*nang\b/.test(aLower)) {
      addUnique(suggestions, 'How does splitting time across London, Geneva, Bangkok, and Da Nang shape your work?', qLower);
    }
    if (suggestions.length >= 2) return suggestions.slice(0, 2);
  }

  // 2. Community Hub / AI & Us
  if (/\bcommunity\b|\bai\s*(?:&|and)\s*us\b|\bmeetup\b|\bwhatsapp\b/.test(combined)) {
    addUnique(suggestions, 'How can someone join an AI & Us session or follow online?', qLower);
    addUnique(suggestions, 'What topics have sparked the sharpest discussions at AI & Us?', qLower);
    if (suggestions.length >= 2) return suggestions.slice(0, 2);
  }

  // 3. Personal biography, education, qualifications, career, religion/worldview
  if (
    /\bwho\s+are\s+you\b|\babout\s+(?:you|yourself)\b|\bmy\s+story\b|\bwhere\s+did\s+you\s+study\b|\bqualifications?\b|\bcv\b|\bbackground\b|\breligion\b|\bfaith\b|\bbeliefs?\b|\bharrow\b/.test(
      qLower
    )
  ) {
    if (/\breligion\b|\bfaith\b|\bbuddhist\b|\batheis|\bphilosoph/.test(combined)) {
      addUnique(suggestions, 'Which philosophers or thinkers most influence how you reason about technology?', qLower);
      addUnique(suggestions, 'How does your view on evidence over dogma shape your work on AI governance?', qLower);
    } else {
      addUnique(suggestions, 'How does combining international law with mathematics and AI shape your research?', qLower);
      addUnique(suggestions, 'What are the main projects and policy initiatives you are focused on right now?', qLower);
    }
    if (suggestions.length >= 2) return suggestions.slice(0, 2);
  }

  // 4. SovDash / Sovereign Intelligence Dashboard
  if (/\bsovdash\b|\bsovereign\s+intelligence\b|\bcesium\b|\bapp\.sovdash\b|\b6,?131\b/.test(combined)) {
    addUnique(suggestions, 'Which geospatial layers and OSINT feeds power the SovDash 3D globe?', qLower);
    addUnique(suggestions, 'How does SovDash link geopolitical signals with global AI regulations?', qLower);
    if (suggestions.length >= 2) return suggestions.slice(0, 2);
  }

  // 5. AI Ethics Intelligence Dashboard / Treaty Matrix / Frontier Models
  if (/\bai\s+ethics\s+(?:intelligence\s+)?dashboard\b|\b195[- ]state\b|\btreaty\s+matrix\b/.test(combined)) {
    addUnique(suggestions, 'Which states support versus oppose a binding LAWS treaty in the matrix?', qLower);
    addUnique(suggestions, 'How do you benchmark frontier AI models on safety and governance?', qLower);
    if (suggestions.length >= 2) return suggestions.slice(0, 2);
  }

  // 6. AI Resources Repository
  if (/\bai\s+resources?\b|\b335\b|\bstarter\s+stack\b|\bawesome[- ]ai\b/.test(combined)) {
    addUnique(suggestions, 'Which tools in your AI Resources Repository give the highest leverage first?', qLower);
    addUnique(suggestions, 'What AI governance and safety frameworks do you recommend starting with?', qLower);
    if (suggestions.length >= 2) return suggestions.slice(0, 2);
  }

  // 7. Specific flagship tools & GitHub repositories
  if (/\blex[- ]machina\b|\bfastmcp\b/.test(combined)) {
    addUnique(suggestions, 'How does Lex Machina expose international law and AI regulations over MCP?', qLower);
    addUnique(suggestions, 'Which jurisdictions and treaties are indexed in the Lex Machina corpus?', qLower);
  } else if (/\blaws\s+simulator\b|\bsim\.sovdash\b/.test(combined)) {
    addUnique(suggestions, 'How does the LAWS Simulator model Article 36 targeting latency and human control?', qLower);
    addUnique(suggestions, 'How have disarmament advocates used the LAWS Simulator in practice?', qLower);
  } else if (/\bsuiji\b|\bweiqi\b|\bbaduk\b|\btsumego\b/.test(combined)) {
    addUnique(suggestions, 'What makes Go such a strong training ground for strategic thinking?', qLower);
    addUnique(suggestions, 'How does Suiji coach beginners through tactical drills and move analysis?', qLower);
  } else if (/\becho\s+realm\b|\becho\s+chamber\b/.test(combined)) {
    addUnique(suggestions, 'How does The Echo Realm use gameplay to teach cognitive inoculation?', qLower);
    addUnique(suggestions, 'What role do algorithmic feeds play in accelerating radicalisation?', qLower);
  } else if (/\brankscope\b|\bai\s+academy\b|\bai\s+wave\b|\bconsulting\b|\badvisory\b|\bagentic\s+launchpad\b/.test(combined)) {
    addUnique(suggestions, 'What does an AI governance advisory engagement or Academy cohort cover?', qLower);
    addUnique(suggestions, 'How can teams move from ad-hoc AI usage to governed agentic workflows?', qLower);
  } else if (/\bgithub\b|\brepositor(?:y|ies)\b|\bopen[- ]source\b/.test(qLower)) {
    addUnique(suggestions, 'Which of your open-source projects are most useful for researchers or lawyers?', qLower);
    addUnique(suggestions, 'Tell me more about SovDash and Lex Machina.', qLower);
  }
  if (suggestions.length >= 2) return suggestions.slice(0, 2);

  // 8. LAWS / IHL / Article 36 / Meaningful Human Control / Warfare
  if (/\barticle\s*36\b|\bihl\b|\bhumanitarian\s+law\b|\bmeaningful\s+human\s+control\b|\bautonomous\s+weapons?\b|\bkiller\s+robots?\b|\bmartens\s+clause\b|\bgaza\b|\blavender\b|\bkill[- ]chain\b/.test(combined)) {
    addUnique(suggestions, 'How would you operationalise this under an Article 36 legal review?', qLower);
    addUnique(suggestions, 'Where does command responsibility sit when targeting is compressed to machine speed?', qLower);
    if (suggestions.length >= 2) return suggestions.slice(0, 2);
  }

  // 9. Medicare hack / AI agents / liability / regulation / stance / governance
  if (/\bmedicare\b|\b84[- ]day\b|\bphp2shell\b|\bliability\b|\baccountability\b|\beu\s+ai\s+act\b|\bvoluntary\b|\bstance\b|\bcompliance\b|\bregulation\b|\bdirector\b/.test(combined)) {
    if (/\bmedicare\b|\b84[- ]day\b|\bbreach\b|\bhack\b/.test(combined)) {
      addUnique(suggestions, 'How would mandatory pre-deployment audits prevent an 84-day breach disclosure gap?', qLower);
    }
    addUnique(suggestions, 'Where should personal or director-level legal liability sit when autonomous systems fail?', qLower);
    addUnique(suggestions, 'Why do voluntary industry commitments fail where binding legal instruments hold?', qLower);
    if (suggestions.length >= 2) return suggestions.slice(0, 2);
  }

  // 10. Philosophy / Spinoza / Context / Books / Imposter Syndrome / Advice
  if (/\bspinoza\b|\bconatus\b|\bmonis|\bsuperposition\b|\bcontext\b|\bimposter\b|\bevidence\s+folder\b|\binfinite\s+game\b/.test(combined)) {
    if (/\bspinoza\b|\bconatus\b/.test(combined)) {
      addUnique(suggestions, 'Where does a Spinozist view of causal power collide with legal responsibility?', qLower);
    } else if (/\bimposter\b|\bconfidence\b|\bevidence\s+folder\b/.test(combined)) {
      addUnique(suggestions, 'How do you structure an Evidence folder so it stays honest rather than self-flattering?', qLower);
    }
    addUnique(suggestions, 'How does that idea translate into concrete institutional or personal habits?', qLower);
    if (suggestions.length >= 2) return suggestions.slice(0, 2);
  }

  // 11. Cited internal archive essay/page hook
  if (citedArchive.length > 0) {
    const first = citedArchive[0].entry;
    const shortTitle = first.title.length > 62 ? `${first.title.slice(0, 59).trimEnd()}…` : first.title;
    if (!qLower.includes(first.title.toLowerCase().slice(0, 18))) {
      addUnique(suggestions, `Can you expand on your perspective in "${shortTitle}"?`, qLower);
    }
  }

  // 12. Clean, topic-anchored general follow-ups (adapts to ANY subject without mismatched debate prompts)
  const topic = extractTopicPhrase(query);
  if (suggestions.length < 2 && topic) {
    if (/\bhow\b|\bwhy\b|\bshould\b|\bis\b|\bdoes\b|\bcan\b/.test(qLower.split(/\s+/)[0] || '')) {
      addUnique(suggestions, `What practical edge cases or limits matter most for ${topic}?`, qLower);
    } else {
      addUnique(suggestions, `How does ${topic} connect to your broader research or projects?`, qLower);
    }
  }
  if (suggestions.length < 2 && citedWeb.length > 0) {
    addUnique(suggestions, 'What primary evidence or legal precedent backs this up?', qLower);
  }
  if (suggestions.length < 2) {
    addUnique(suggestions, 'Can you walk through a concrete real-world example of this?', qLower);
  }
  if (suggestions.length < 2) {
    addUnique(suggestions, 'What is the most overlooked implication here?', qLower);
  }

  return suggestions.slice(0, 2);
}
