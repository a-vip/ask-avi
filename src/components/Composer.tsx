import {
  ArrowUp,
  BookOpen,
  Brain,
  Check,
  ChevronDown,
  FileText,
  Gauge,
  Globe,
  Link2,
  Loader2,
  Lock,
  Mic,
  MicOff,
  Paperclip,
  Presentation,
  Settings,
  Sparkles,
  Square,
  X,
  Zap,
} from 'lucide-react';
import { useEffect, useRef, useState } from 'react';
import { ENGINE_OPTIONS, THINKING_EFFORTS } from '../data/persona';
import type { AttachedContext, EngineId, ThinkingEffort } from '../types/chat';
import {
  allocateContextBudget,
  extractFileContext,
  fetchUrlContext,
  getContextBudgetLimits,
  SUPPORTED_FILE_ACCEPT,
} from '../utils/contextExtractor';

interface ComposerProps {
  value: string;
  onChange: (val: string) => void;
  onSubmit: () => void;
  onStop: () => void;
  isStreaming: boolean;
  engineId: EngineId;
  webSearchEnabled: boolean;
  onSelectEngine: (id: EngineId) => void;
  onToggleWebSearch: () => void;
  onOpenSettings: () => void;
  thinkingEffort: ThinkingEffort;
  onChangeThinkingEffort: (effort: ThinkingEffort) => void;
  attachedContext?: AttachedContext | null;
  onAttachContext?: (ctx: AttachedContext | null) => void;
  attachedContexts?: AttachedContext[];
  onAttachContexts?: (items: AttachedContext[]) => void;
  onOpenDossierPicker: () => void;
  isAdmin?: boolean;
  isAuthenticated?: boolean;
  onRequireSignIn?: (pendingEngineId?: EngineId, customNotice?: string) => void;
  proxyUrl?: string;
  sessionToken?: string;
  centered?: boolean;
  inputRef?: React.RefObject<HTMLTextAreaElement | null>;
}

interface SpeechRecognitionAlternative {
  transcript: string;
}
interface SpeechRecognitionResult {
  0: SpeechRecognitionAlternative;
  isFinal: boolean;
}
interface SpeechRecognitionEvent {
  results: ArrayLike<SpeechRecognitionResult>;
}
interface SpeechRecognitionInstance {
  lang: string;
  interimResults: boolean;
  continuous: boolean;
  onresult: ((e: SpeechRecognitionEvent) => void) | null;
  onerror: (() => void) | null;
  onend: (() => void) | null;
  start: () => void;
  stop: () => void;
}

export function Composer({
  value,
  onChange,
  onSubmit,
  onStop,
  isStreaming,
  engineId,
  webSearchEnabled,
  onSelectEngine,
  onToggleWebSearch,
  onOpenSettings,
  thinkingEffort,
  onChangeThinkingEffort,
  attachedContext = null,
  onAttachContext,
  attachedContexts,
  onAttachContexts,
  onOpenDossierPicker,
  isAdmin = false,
  isAuthenticated = false,
  onRequireSignIn,
  proxyUrl,
  sessionToken,
  centered = false,
  inputRef: externalRef,
}: ComposerProps) {
  const internalRef = useRef<HTMLTextAreaElement>(null);
  const textareaRef = externalRef ?? internalRef;
  const fileInputRef = useRef<HTMLInputElement>(null);
  const styleMenuRef = useRef<HTMLDivElement>(null);
  const attachMenuRef = useRef<HTMLDivElement>(null);
  const modelMenuRef = useRef<HTMLDivElement>(null);

  const [styleOpen, setStyleOpen] = useState(false);
  const [attachOpen, setAttachOpen] = useState(false);
  const [modelOpen, setModelOpen] = useState(false);
  const [popoverDir, setPopoverDir] = useState<'up' | 'down'>('up');
  const [linkMode, setLinkMode] = useState(false);
  const [urlDraft, setUrlDraft] = useState('');
  const [isExtracting, setIsExtracting] = useState(false);
  const [attachError, setAttachError] = useState('');
  const [isListening, setIsListening] = useState(false);
  const recognitionRef = useRef<SpeechRecognitionInstance | null>(null);

  const anyMenuOpen = attachOpen || styleOpen || modelOpen;

  const computePopoverDir = (anchorEl: HTMLElement | null, estimatedHeight: number): 'up' | 'down' => {
    if (typeof window === 'undefined' || !anchorEl || window.innerWidth <= 640) {
      return 'up';
    }
    const rect = anchorEl.getBoundingClientRect();
    const spaceAbove = rect.top - 58;
    const spaceBelow = window.innerHeight - rect.bottom - 16;
    if (spaceAbove < estimatedHeight && spaceBelow > spaceAbove) {
      return 'down';
    }
    return 'up';
  };

  const rawContexts: AttachedContext[] =
    attachedContexts !== undefined
      ? attachedContexts
      : attachedContext
        ? [attachedContext]
        : [];
  const limits = getContextBudgetLimits(isAuthenticated);
  const budget = allocateContextBudget(rawContexts, isAuthenticated);
  const items = budget.items;
  const remainingSlots = Math.max(0, limits.maxItems - items.length);

  const showCapacityWarning = () => {
    const noun = limits.maxItems === 1 ? 'item' : 'items';
    setAttachError(`Context limit reached (${limits.maxItems} ${noun} max). Remove an item to add another.`);
  };

  const commitContexts = (next: AttachedContext[]) => {
    const allocated = allocateContextBudget(next, isAuthenticated).items;
    if (onAttachContexts) {
      onAttachContexts(allocated);
    } else if (onAttachContext) {
      onAttachContext(allocated[0] ?? null);
    }
  };

  const speechSupported =
    typeof window !== 'undefined' &&
    ('SpeechRecognition' in window || 'webkitSpeechRecognition' in window);

  const activeEffort =
    THINKING_EFFORTS.find((e) => e.id === thinkingEffort) ?? THINKING_EFFORTS[0];
  const EffortIcon =
    thinkingEffort === 'deep' ? Brain : thinkingEffort === 'medium' ? Gauge : Zap;
  const activeEngine = ENGINE_OPTIONS.find((o) => o.id === engineId) ?? ENGINE_OPTIONS[0];

  // Auto-resize textarea smoothly
  useEffect(() => {
    const el = textareaRef.current;
    if (!el) return;
    el.style.height = 'auto';
    el.style.height = `${Math.min(el.scrollHeight, 210)}px`;
  }, [value, textareaRef]);

  useEffect(() => {
    const handleClickOutside = (e: MouseEvent) => {
      if (styleMenuRef.current && !styleMenuRef.current.contains(e.target as Node)) {
        setStyleOpen(false);
      }
      if (attachMenuRef.current && !attachMenuRef.current.contains(e.target as Node)) {
        setAttachOpen(false);
      }
      if (modelMenuRef.current && !modelMenuRef.current.contains(e.target as Node)) {
        setModelOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      if (!isStreaming && value.trim().length > 0) {
        onSubmit();
      }
    }
  };

  const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = Array.from(e.target.files ?? []);
    e.target.value = '';
    if (files.length === 0) return;

    if (remainingSlots <= 0) {
      showCapacityWarning();
      return;
    }

    setAttachError('');
    setIsExtracting(true);
    const chosen = files.slice(0, remainingSlots);
    const added: AttachedContext[] = [];
    const failures: string[] = [];

    try {
      for (const file of chosen) {
        try {
          const ctx = await extractFileContext(file);
          added.push(ctx);
        } catch (err) {
          failures.push(err instanceof Error ? err.message : `Could not read "${file.name}".`);
        }
      }

      if (added.length > 0) {
        commitContexts([...items, ...added]);
      }

      if (files.length > chosen.length) {
        failures.push(
          `Only the first ${chosen.length} file${chosen.length === 1 ? '' : 's'} fit the ${limits.maxItems}-item cap.`
        );
      }

      if (failures.length > 0) {
        setAttachError(failures[0]);
      } else {
        setAttachOpen(false);
      }
    } finally {
      setIsExtracting(false);
    }
  };

  const handleAddLink = async (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    if (remainingSlots <= 0) {
      showCapacityWarning();
      return;
    }
    setAttachError('');
    setIsExtracting(true);
    try {
      const ctx = await fetchUrlContext(urlDraft, sessionToken, proxyUrl);
      commitContexts([...items, ctx]);
      setUrlDraft('');
      setLinkMode(false);
      setAttachOpen(false);
    } catch (err) {
      setAttachError(err instanceof Error ? err.message : 'Unable to fetch web link.');
    } finally {
      setIsExtracting(false);
    }
  };

  const toggleVoiceInput = () => {
    if (!speechSupported) return;
    if (isListening && recognitionRef.current) {
      recognitionRef.current.stop();
      setIsListening(false);
      return;
    }

    const win = window as unknown as {
      SpeechRecognition?: new () => SpeechRecognitionInstance;
      webkitSpeechRecognition?: new () => SpeechRecognitionInstance;
    };
    const Ctor = win.SpeechRecognition ?? win.webkitSpeechRecognition;
    if (!Ctor) return;

    const rec = new Ctor();
    rec.lang = 'en-GB';
    rec.interimResults = true;
    rec.continuous = false;
    const baseText = value;

    rec.onresult = (ev) => {
      let transcript = '';
      for (let i = 0; i < ev.results.length; i++) {
        transcript += ev.results[i][0].transcript;
      }
      onChange((baseText ? `${baseText.trimEnd()} ` : '') + transcript.trim());
    };
    rec.onerror = () => setIsListening(false);
    rec.onend = () => setIsListening(false);

    recognitionRef.current = rec;
    setIsListening(true);
    rec.start();
  };

  return (
    <div className={`composer-wrap ${centered ? 'centered' : 'docked'}`}>
      {anyMenuOpen && (
        <div
          className="composer-sheet-backdrop"
          aria-hidden="true"
          onClick={() => {
            setAttachOpen(false);
            setStyleOpen(false);
            setModelOpen(false);
          }}
        />
      )}
      <div className="composer-pill">
        {items.length > 0 && (
          <div className="attached-chip-row">
            {items.map((ctx) => {
              const kind = ctx.kind ?? 'text';
              const KindIcon =
                kind === 'link'
                  ? Link2
                  : kind === 'slides'
                    ? Presentation
                    : kind === 'dossier'
                      ? BookOpen
                      : FileText;
              const badgeLabel =
                kind === 'dossier'
                  ? 'DOSSIER'
                  : kind === 'slides'
                    ? 'SLIDES'
                    : kind === 'link'
                      ? 'LINK'
                      : kind === 'pdf'
                        ? 'PDF'
                        : kind === 'doc'
                          ? 'DOC'
                          : 'TEXT';
              return (
                <div
                  key={ctx.id}
                  className="attached-chip"
                  title={
                    ctx.sourceUrl
                      ? `${ctx.title} (${ctx.sourceUrl})`
                      : ctx.trimmed
                        ? `${ctx.title} · compacted to preserve token budget`
                        : ctx.title
                  }
                >
                  <KindIcon size={13} />
                  <span className="attached-kind-tag">{badgeLabel}</span>
                  <span className="attached-title">{ctx.title}</span>
                  <button
                    type="button"
                    className="attached-remove"
                    onClick={() => commitContexts(items.filter((x) => x.id !== ctx.id))}
                    aria-label={`Remove attachment ${ctx.title}`}
                  >
                    <X size={13} />
                  </button>
                </div>
              );
            })}
            {budget.trimmedAny && (
              <span
                className="attached-budget-warning"
                title="Long context was automatically shortened to fit model budget"
              >
                <span>Trimmed to fit budget</span>
                {!isAuthenticated && (
                  <button
                    type="button"
                    className="popover-unlock-btn"
                    onClick={() =>
                      onRequireSignIn?.(
                        undefined,
                        'Unlock frontier models, deeper context, and saved conversations.'
                      )
                    }
                  >
                    Sign in for more →
                  </button>
                )}
              </span>
            )}
          </div>
        )}

        <textarea
          ref={textareaRef}
          rows={1}
          value={value}
          onChange={(e) => onChange(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="How can I help you today?"
          aria-label="Message Ask Avi"
          className="composer-input"
        />

        <div className="composer-toolbar">
          <div className="composer-tools-left">
            <div className="popover-anchor" ref={attachMenuRef}>
              <button
                type="button"
                className={`tool-chip-btn ${items.length > 0 ? 'has-items' : ''}`}
                onClick={() => {
                  setStyleOpen(false);
                  setModelOpen(false);
                  setAttachError('');
                  setLinkMode(false);
                  setPopoverDir(computePopoverDir(attachMenuRef.current, 240));
                  setAttachOpen((p) => !p);
                }}
                title="Attach dossiers, PDFs, docs, slides, text files, or web links"
              >
                <Paperclip size={15} />
                <span className="hide-xs">Context</span>
              </button>

              {attachOpen && (
                <div className={`composer-popover composer-popover-context ${popoverDir === 'down' ? 'open-down' : ''}`}>
                  <div className="sheet-drag-handle" aria-hidden="true" />
                  <div className="sheet-mobile-head">
                    <span className="popover-title">Add Context</span>
                    <button
                      type="button"
                      className="sheet-close-btn"
                      onClick={() => setAttachOpen(false)}
                      aria-label="Close context menu"
                    >
                      <X size={16} />
                    </button>
                  </div>
                  <button
                    type="button"
                    className="popover-item"
                    disabled={isExtracting}
                    onClick={() => {
                      if (remainingSlots <= 0) {
                        showCapacityWarning();
                        return;
                      }
                      setAttachOpen(false);
                      onOpenDossierPicker();
                    }}
                  >
                    <BookOpen size={14} />
                    <strong>Attach a dossier</strong>
                  </button>
                  <button
                    type="button"
                    className="popover-item"
                    disabled={isExtracting}
                    onClick={() => {
                      if (remainingSlots <= 0) {
                        showCapacityWarning();
                        return;
                      }
                      fileInputRef.current?.click();
                    }}
                  >
                    {isExtracting ? <Loader2 size={14} className="spin" /> : <FileText size={14} />}
                    <strong>Upload PDF, Docs, Slides, Text…</strong>
                  </button>
                  {!linkMode ? (
                    <button
                      type="button"
                      className="popover-item"
                      disabled={isExtracting}
                      onClick={() => {
                        if (remainingSlots <= 0) {
                          showCapacityWarning();
                          return;
                        }
                        setAttachError('');
                        setLinkMode(true);
                      }}
                    >
                      <Link2 size={14} />
                      <strong>Add web link (URL)</strong>
                    </button>
                  ) : (
                    <form className="popover-link-form" onSubmit={handleAddLink}>
                      <input
                        type="url"
                        className="popover-link-input"
                        value={urlDraft}
                        onChange={(e) => setUrlDraft(e.target.value)}
                        placeholder="https://example.com/article"
                        aria-label="Web link URL"
                        autoFocus
                        disabled={isExtracting}
                      />
                      <div className="popover-link-actions">
                        <button
                          type="button"
                          className="popover-link-cancel"
                          onClick={() => {
                            setLinkMode(false);
                            setAttachError('');
                          }}
                          disabled={isExtracting}
                        >
                          Cancel
                        </button>
                        <button
                          type="submit"
                          className="popover-link-submit"
                          disabled={isExtracting || !urlDraft.trim()}
                        >
                          {isExtracting ? 'Fetching…' : 'Attach'}
                        </button>
                      </div>
                    </form>
                  )}
                  {attachError && (
                    <div className="popover-context-warning">
                      <p className="popover-context-error">{attachError}</p>
                      {!isAuthenticated && remainingSlots <= 0 && (
                        <button
                          type="button"
                          className="popover-unlock-btn"
                          onClick={() => {
                            setAttachOpen(false);
                            onRequireSignIn?.(
                              undefined,
                              'Unlock frontier models, deeper context, and saved conversations.'
                            );
                          }}
                        >
                          Sign in for up to 4 items →
                        </button>
                      )}
                    </div>
                  )}
                </div>
              )}
              <input
                ref={fileInputRef}
                type="file"
                multiple
                accept={SUPPORTED_FILE_ACCEPT}
                onChange={handleFileChange}
                hidden
              />
            </div>

            <div className="popover-anchor" ref={styleMenuRef}>
              <button
                type="button"
                className="tool-chip-btn effort-chip-btn"
                onClick={() => {
                  setAttachOpen(false);
                  setModelOpen(false);
                  setPopoverDir(computePopoverDir(styleMenuRef.current, 260));
                  setStyleOpen((p) => !p);
                }}
                aria-expanded={styleOpen}
                aria-haspopup="menu"
                title={`Thinking effort: ${activeEffort.label} — ${activeEffort.shortDesc}`}
              >
                <EffortIcon size={13} className="effort-chip-icon" />
                <span className={thinkingEffort === 'deep' ? 'hide-xs' : ''}>{activeEffort.label}</span>
                {thinkingEffort === 'deep' && <span className="show-xs">Deep</span>}
                <ChevronDown size={13} />
              </button>

              {styleOpen && (
                <div
                  className={`composer-popover style-popover ${popoverDir === 'down' ? 'open-down' : ''}`}
                  role="menu"
                  aria-label="Thinking effort"
                >
                  <div className="sheet-drag-handle" aria-hidden="true" />
                  <div className="popover-head-row">
                    <div className="popover-title">Thinking Effort</div>
                    <button
                      type="button"
                      className="sheet-close-btn"
                      onClick={() => setStyleOpen(false)}
                      aria-label="Close thinking effort menu"
                    >
                      <X size={16} />
                    </button>
                  </div>
                  {THINKING_EFFORTS.map((effort) => (
                    <button
                      key={effort.id}
                      type="button"
                      role="menuitemradio"
                      aria-checked={thinkingEffort === effort.id}
                      className={`popover-item ${thinkingEffort === effort.id ? 'selected' : ''}`}
                      onClick={() => {
                        onChangeThinkingEffort(effort.id);
                        setStyleOpen(false);
                      }}
                    >
                      <div className="effort-item-copy">
                        <strong className="style-item-text">{effort.label}</strong>
                        <span className="effort-item-desc">{effort.shortDesc}</span>
                      </div>
                      {thinkingEffort === effort.id && <Check size={14} className="check-icon" />}
                    </button>
                  ))}
                </div>
              )}
            </div>
          </div>

          <div className="composer-tools-right">
            <div className="popover-anchor" ref={modelMenuRef}>
              <button
                type="button"
                className="composer-model-btn"
                onClick={() => {
                  setAttachOpen(false);
                  setStyleOpen(false);
                  setPopoverDir(computePopoverDir(modelMenuRef.current, 420));
                  setModelOpen((p) => !p);
                }}
                aria-expanded={modelOpen}
                aria-haspopup="listbox"
                title="Switch reasoning model"
              >
                <span className="composer-model-name">{activeEngine.shortName}</span>
                <ChevronDown size={13} className={`chevron ${modelOpen ? 'open' : ''}`} />
              </button>

              {modelOpen && (
                <div
                  className={`model-dropdown composer-model-dropdown ${popoverDir === 'down' ? 'open-down' : ''}`}
                  role="listbox"
                  aria-label="Choose model"
                >
                  <div className="sheet-drag-handle" aria-hidden="true" />
                  <div className="dropdown-head">
                    <span>Model</span>
                    <div className="dropdown-head-actions">
                      <button
                        type="button"
                        className={`web-toggle-chip ${webSearchEnabled ? 'active' : ''}`}
                        onClick={onToggleWebSearch}
                        title="Toggle live internet search & reference grounding"
                      >
                        <Globe size={11} />
                        <span>{webSearchEnabled ? 'Web Search On' : 'Web Search Off'}</span>
                      </button>
                      <button
                        type="button"
                        className="sheet-close-btn"
                        onClick={() => setModelOpen(false)}
                        aria-label="Close model selector"
                      >
                        <X size={16} />
                      </button>
                    </div>
                  </div>

                  {ENGINE_OPTIONS.filter((opt) => isAdmin || opt.id !== 'custom-api').map((opt) => {
                    const selected = opt.id === engineId;
                    const locked = Boolean(opt.requiresAuth && !isAuthenticated);
                    return (
                      <button
                        key={opt.id}
                        type="button"
                        role="option"
                        aria-selected={selected}
                        aria-disabled={locked || undefined}
                        className={`model-option ${selected ? 'selected' : ''} ${locked ? 'locked' : ''}`}
                        onClick={() => {
                          if (locked) {
                            setModelOpen(false);
                            onRequireSignIn?.(opt.id);
                            return;
                          }
                          onSelectEngine(opt.id);
                          setModelOpen(false);
                          if (opt.id === 'custom-api' && isAdmin) {
                            onOpenSettings();
                          }
                        }}
                      >
                        <div className="model-option-top">
                          <div className="model-option-title">
                            {locked ? <Lock size={14} className="lock-icon" /> : <Sparkles size={14} />}
                            <span>{opt.name}</span>
                          </div>
                          <div className="model-option-badges">
                            {locked ? (
                              <span className="size-badge size-badge-auth">Sign in</span>
                            ) : (
                              <span className="size-badge">{opt.badge}</span>
                            )}
                            {selected && !locked && <Check size={14} className="check-icon" />}
                          </div>
                        </div>
                        <p className="model-option-desc">
                          {locked
                            ? `${opt.description} Unlock free with an account.`
                            : opt.description}
                        </p>
                      </button>
                    );
                  })}

                  <div className="dropdown-footer">
                    <button
                      type="button"
                      className="dropdown-settings-link"
                      onClick={() => {
                        setModelOpen(false);
                        onOpenSettings();
                      }}
                    >
                      <Settings size={13} />
                      <span>{isAdmin ? 'Admin & API Settings' : 'Settings'}</span>
                    </button>
                  </div>
                </div>
              )}
            </div>

            {speechSupported && (
              <button
                type="button"
                className={`icon-btn mic-btn ${isListening ? 'listening' : ''}`}
                onClick={toggleVoiceInput}
                title={isListening ? 'Stop listening' : 'Voice dictation'}
                aria-label={isListening ? 'Stop voice dictation' : 'Start voice dictation'}
              >
                {isListening ? <MicOff size={17} /> : <Mic size={17} />}
              </button>
            )}

            {isStreaming ? (
              <button
                type="button"
                className="send-btn stop"
                onClick={onStop}
                title="Stop generating"
                aria-label="Stop generating"
              >
                <Square size={14} fill="currentColor" />
              </button>
            ) : (
              <button
                type="button"
                className="send-btn"
                onClick={onSubmit}
                disabled={value.trim().length === 0}
                title="Send message (Enter)"
                aria-label="Send message"
              >
                <ArrowUp size={18} strokeWidth={2.3} />
              </button>
            )}
          </div>
        </div>
      </div>

      {centered ? (
        thinkingEffort === 'fast' && (
          <p className="effort-hint-line">
            Fast answers on · Switch to{' '}
            <button
              type="button"
              className="effort-hint-link"
              onClick={() => onChangeThinkingEffort('medium')}
            >
              Medium
            </button>{' '}
            or{' '}
            <button
              type="button"
              className="effort-hint-link"
              onClick={() => onChangeThinkingEffort('deep')}
            >
              Deep Reasoning
            </button>{' '}
            for fuller depth
          </p>
        )
      ) : (
        <p
          className="composer-disclaimer"
          title="AI proxy grounded in Avi Perera's published writings, research dossiers, and verifiable inline citations."
        >
          Ask Avi is AI and can make mistakes. Please double-check responses.
        </p>
      )}
    </div>
  );
}
