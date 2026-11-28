export type ThemeMode = 'dark' | 'light';

export type EngineId =
  | 'oss-reasoning'
  | 'oss-fast'
  | 'gemini-flash'
  | 'gemini-pro'
  | 'custom-api';

export type EngineProviderKind = 'open-source' | 'google' | 'custom';

export type ThinkingEffort = 'fast' | 'medium' | 'deep';

export type VoiceStyle = 'standard' | 'blunt' | 'academic' | 'mentor';

export interface KnowledgeEntry {
  id: string;
  title: string;
  category: string;
  date: string;
  url: string;
  doi: string;
  keywords: string[];
  summary: string;
  chunks: string[];
  justPublished?: boolean;
  liveIngested?: boolean;
  contentHash?: string;
}

export interface KnowledgeCorpus {
  generatedAt: string;
  author: string;
  canonicalSite: string;
  totalEntries: number;
  entries: KnowledgeEntry[];
}

export interface RetrievedSource {
  index: number;
  entry: KnowledgeEntry;
  score: number;
  matchedTerms: string[];
  snippet: string;
}

export interface WebSource {
  index: number;
  title: string;
  url: string;
  snippet?: string;
}

export type AttachedContextKind = 'dossier' | 'pdf' | 'doc' | 'slides' | 'link' | 'text';

export interface AttachedContext {
  id: string;
  title: string;
  content: string;
  sourceUrl?: string;
  kind?: AttachedContextKind;
  originalChars?: number;
  trimmed?: boolean;
}

export type ReasoningStepKind =
  | 'plan'
  | 'archive'
  | 'web'
  | 'explore'
  | 'critique'
  | 'synthesize';

export interface ReasoningStep {
  id: string;
  kind: ReasoningStepKind;
  title: string;
  detail?: string;
  items?: string[];
  status: 'running' | 'done';
}

export interface ChatMessage {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  thoughts?: string;
  reasoningSteps?: ReasoningStep[];
  thinkingMs?: number;
  thinkingPhase?: string;
  isThinking?: boolean;
  webSearchQueries?: string[];
  webSources?: WebSource[];
  createdAt: number;
  engineUsed?: EngineId;
  modelLabel?: string;
  thinkingEffort?: ThinkingEffort;
  voiceStyle?: VoiceStyle;
  sources?: RetrievedSource[];
  retrievalMs?: number;
  topRagScore?: number;
  ragMatchCount?: number;
  isContentGap?: boolean;
  gapTopic?: string;
  complexityTier?: 'fast-trivial' | 'focused-direct' | 'deep-deliberative';
  followUps?: string[];
  attachedContext?: AttachedContext;
  attachedContexts?: AttachedContext[];
  feedback?: 'up' | 'down' | null;
  isStreaming?: boolean;
  needsBackendSetup?: boolean;
  needsAuth?: boolean;
  error?: string;
}

export interface ChatThread {
  id: string;
  title: string;
  createdAt: number;
  updatedAt: number;
  pinned?: boolean;
  messages: ChatMessage[];
}

export type GeminiModelId =
  | 'gemini-3-flash-preview'
  | 'gemini-3.8-flash'
  | 'gemini-3.5-flash'
  | 'gemini-flash-lite-latest'
  | 'gemini-4-hydrogen'
  | 'gemini-3.1-pro-preview'
  | 'gemini-pro-latest';

export interface EngineOption {
  id: EngineId;
  name: string;
  shortName: string;
  badge: string;
  description: string;
  providerKind: EngineProviderKind;
  requiresAuth?: boolean;
  geminiModelId?: GeminiModelId;
  geminiFallbackModels?: GeminiModelId[];
  thinkingBudget?: number;
}

export interface CustomApiConfig {
  endpointUrl: string;
  apiKey: string;
  modelName: string;
}

export interface UserProfile {
  id?: string;
  name: string;
  email?: string;
  picture?: string;
  provider?: 'google' | 'email' | 'wordpress' | 'local';
  isAdmin?: boolean;
  sessionToken?: string;
  marketingOptIn?: boolean;
  signedInAt: number;
}

export interface AppSettings {
  theme: ThemeMode;
  engineId: EngineId;
  thinkingEffort: ThinkingEffort;
  voiceStyle?: VoiceStyle;
  webSearchEnabled: boolean;
  groqApiKey: string;
  openRouterApiKey: string;
  geminiApiKey: string;
  proxyUrl: string;
  customApi: CustomApiConfig;
}
