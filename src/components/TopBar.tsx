import { BookOpen, Download, EyeOff, LogIn, Moon, PanelLeft, Sun } from 'lucide-react';
import type { ThemeMode } from '../types/chat';

interface TopBarProps {
  sidebarOpen: boolean;
  theme: ThemeMode;
  isTemporaryChat: boolean;
  canExport: boolean;
  knowledgeOpen: boolean;
  isAuthenticated?: boolean;
  hasMessages?: boolean;
  onOpenSignIn?: () => void;
  onOpenSidebar: () => void;
  onToggleTheme: () => void;
  onToggleTemporary: () => void;
  onExportChat: () => void;
  onToggleKnowledge: () => void;
}

export function TopBar({
  sidebarOpen,
  theme,
  isTemporaryChat,
  canExport,
  knowledgeOpen,
  isAuthenticated = false,
  hasMessages = false,
  onOpenSignIn,
  onOpenSidebar,
  onToggleTheme,
  onToggleTemporary,
  onExportChat,
  onToggleKnowledge,
}: TopBarProps) {
  return (
    <header className="topbar">
      <div className="topbar-left">
        {!sidebarOpen && (
          <button
            type="button"
            className="icon-btn"
            onClick={onOpenSidebar}
            title="Open sidebar"
            aria-label="Open sidebar"
          >
            <PanelLeft size={19} />
          </button>
        )}

        {isTemporaryChat && (
          <span
            className="temp-badge hide-sm"
            title="Temporary chat: this conversation will not be saved"
          >
            <EyeOff size={13} />
            <span>Temporary</span>
          </span>
        )}
      </div>

      <div className="topbar-right">
        {!isAuthenticated && onOpenSignIn && (
          <button
            type="button"
            className="topbar-signin-save-btn"
            onClick={onOpenSignIn}
            title={
              hasMessages
                ? 'Sign in to save this conversation to your account'
                : 'Sign in or create a free account to save chats'
            }
          >
            <LogIn size={14} />
            {hasMessages ? (
              <>
                <span className="hide-sm">Sign in to save chat</span>
                <span className="show-sm">Save chat</span>
              </>
            ) : (
              <span>Sign in</span>
            )}
          </button>
        )}

        <button
          type="button"
          className={`icon-btn temp-toggle-btn ${isTemporaryChat ? 'active-pill' : ''}`}
          onClick={onToggleTemporary}
          aria-pressed={isTemporaryChat}
          title={isTemporaryChat ? 'Temporary chat active — click to save chats' : 'Temporary chat (not saved)'}
          aria-label="Toggle temporary chat"
        >
          <EyeOff size={17} />
        </button>

        {canExport && (
          <button
            type="button"
            className="icon-btn topbar-export-btn"
            onClick={onExportChat}
            title="Export conversation as Markdown"
            aria-label="Export conversation as Markdown"
          >
            <Download size={17} />
          </button>
        )}

        <button
          type="button"
          className={`topbar-dossiers-btn ${knowledgeOpen ? 'active' : ''}`}
          onClick={onToggleKnowledge}
          title="Open Avi Dossiers Explorer"
          aria-label="Open Avi Dossiers Explorer"
        >
          <BookOpen size={15} />
          <span className="hide-xs">Dossiers</span>
        </button>

        <button
          type="button"
          className="icon-btn"
          onClick={onToggleTheme}
          title={`Switch to ${theme === 'dark' ? 'light' : 'dark'} theme`}
          aria-label={`Switch to ${theme === 'dark' ? 'light' : 'dark'} theme`}
        >
          {theme === 'dark' ? <Sun size={17} /> : <Moon size={17} />}
        </button>
      </div>
    </header>
  );
}
