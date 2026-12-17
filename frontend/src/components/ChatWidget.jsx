import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import Icon from './Icon';
import { useAuth } from '../hooks/useAuth';
import { streamChat } from '../services/api';

const WELCOME_MESSAGE = "Hi! I'm your AI assistant. I can help with learning, careers, interview prep, or any question you have.";

const SUGGESTED_PROMPTS = [
  'Help me choose a career.',
  'How can I change my career?',
  'Explain artificial intelligence in simple words.',
  'What skills should I learn for my target career?',
  'Help me prepare for an interview.',
  'Which certifications can improve my professional skills?',
];

const markdownComponents = {
  h1: ({ children }) => <h4 className="chat-md-heading">{children}</h4>,
  h2: ({ children }) => <h4 className="chat-md-heading">{children}</h4>,
  h3: ({ children }) => <h5 className="chat-md-heading">{children}</h5>,
  h4: ({ children }) => <h5 className="chat-md-heading">{children}</h5>,
  p: ({ children }) => <p className="chat-md-paragraph">{children}</p>,
  ul: ({ children }) => <ul className="chat-md-list">{children}</ul>,
  ol: ({ children }) => <ol className="chat-md-list">{children}</ol>,
  li: ({ children }) => <li className="chat-md-list-item">{children}</li>,
  a: ({ href, children }) => (
    <a className="chat-md-link" href={href} target="_blank" rel="noreferrer noopener">
      {children}
    </a>
  ),
  blockquote: ({ children }) => <blockquote className="chat-md-quote">{children}</blockquote>,
  pre: ({ children }) => <pre className="chat-code-block">{children}</pre>,
  code: ({ className, children }) => {
    const isBlock = Boolean(className) || String(children).includes('\n');
    if (!isBlock) return <code className="chat-inline-code">{children}</code>;
    return <code className={className || ''}>{children}</code>;
  },
  table: ({ children }) => (
    <div className="chat-table-wrap"><table className="chat-md-table">{children}</table></div>
  ),
};

function initialMessages() {
  return [{ id: 'welcome', role: 'assistant', content: WELCOME_MESSAGE, welcome: true }];
}

export default function ChatWidget() {
  const { user } = useAuth();
  const [open, setOpen] = useState(false);
  const [messages, setMessages] = useState(initialMessages);
  const [input, setInput] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [copiedId, setCopiedId] = useState('');
  const abortRef = useRef(null);
  const counterRef = useRef(0);
  const scrollRef = useRef(null);
  const textareaRef = useRef(null);

  const nextId = useCallback(() => {
    counterRef.current += 1;
    return `chat-${Date.now()}-${counterRef.current}`;
  }, []);

  useEffect(() => {
    if (!open) return undefined;
    const handleKeyDown = (event) => {
      if (event.key === 'Escape') setOpen(false);
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [open]);

  useEffect(() => {
    if (!open || !scrollRef.current) return;
    scrollRef.current.scrollTo({
      top: scrollRef.current.scrollHeight,
      behavior: messages.length > 2 ? 'smooth' : 'auto',
    });
  }, [messages, open, busy]);

  useEffect(() => {
    const element = textareaRef.current;
    if (!element) return;
    element.style.height = 'auto';
    element.style.height = `${Math.min(element.scrollHeight, 130)}px`;
  }, [input, open]);

  useEffect(() => () => abortRef.current?.abort(), []);

  const history = useMemo(
    () => messages
      .filter((message) => !message.welcome && message.content.trim())
      .slice(-11)
      .map(({ role, content }) => ({ role, content })),
    [messages],
  );

  const resetConversation = useCallback(() => {
    abortRef.current?.abort();
    abortRef.current = null;
    setBusy(false);
    setError('');
    setInput('');
    setCopiedId('');
    setMessages(initialMessages());
  }, []);

  const sendMessage = useCallback(async (rawText) => {
    const text = String(rawText || '').trim();
    if (!text || busy) return;

    const userId = nextId();
    const assistantId = nextId();
    const controller = new AbortController();
    abortRef.current = controller;
    setBusy(true);
    setError('');
    setInput('');
    setMessages((current) => [
      ...current,
      { id: userId, role: 'user', content: text },
      { id: assistantId, role: 'assistant', content: '', pending: true },
    ]);

    let accumulated = '';
    try {
      await streamChat(
        {
          message: text,
          history,
          include_career_context: Boolean(user),
        },
        {
          signal: controller.signal,
          onDelta: (delta) => {
            accumulated += delta;
            setMessages((current) => current.map((message) => (
              message.id === assistantId ? { ...message, content: accumulated } : message
            )));
          },
        },
      );
    } catch (streamError) {
      if (streamError?.name !== 'AbortError') {
        setError(streamError?.message || 'The AI service is unavailable. Please try again.');
      }
    } finally {
      if (abortRef.current === controller) abortRef.current = null;
      setMessages((current) => current.map((message) => (
        message.id === assistantId ? { ...message, pending: false } : message
      )));
      setBusy(false);
    }
  }, [busy, history, nextId, user]);

  const handleSubmit = useCallback((event) => {
    event.preventDefault();
    sendMessage(input);
  }, [input, sendMessage]);

  const handleKeyDown = useCallback((event) => {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      sendMessage(input);
    }
  }, [input, sendMessage]);

  const copyMessage = useCallback(async (id, content) => {
    try {
      await navigator.clipboard.writeText(content);
      setCopiedId(id);
      window.setTimeout(() => setCopiedId((current) => (current === id ? '' : current)), 1800);
    } catch {
      setError('Copy failed. Select the response text and copy it manually.');
    }
  }, []);

  const hasUserMessages = messages.some((message) => message.role === 'user');

  return (
    <div className="chat-widget">
      {open && (
        <section className="chat-panel" role="dialog" aria-label="AI assistant chat">
          <header className="chat-header">
            <div className="chat-header-identity">
              <span className="chat-header-icon"><Icon name="bot" size={21} /></span>
              <span>
                <strong>AI Assistant</strong>
                <small>For students, employees, and everyday questions</small>
              </span>
            </div>
            <div className="chat-header-actions">
              <button
                type="button"
                className="chat-icon-btn"
                onClick={resetConversation}
                disabled={busy}
                title="Start a new chat"
                aria-label="Start a new chat"
              >
                <Icon name="plus" size={18} />
              </button>
              <button
                type="button"
                className="chat-icon-btn"
                onClick={() => setOpen(false)}
                title="Close chat"
                aria-label="Close chat"
              >
                <Icon name="x-circle" size={19} />
              </button>
            </div>
          </header>

          <div className="chat-messages" ref={scrollRef} aria-live="polite" aria-busy={busy}>
            {messages.map((message) => (
              <article
                key={message.id}
                className={`chat-message chat-message-${message.role}${message.pending ? ' pending' : ''}`}
              >
                {message.role === 'assistant' && (
                  <span className="chat-message-avatar" aria-hidden="true"><Icon name="bot" size={15} /></span>
                )}
                <div className="chat-message-body">
                  {message.role === 'assistant' ? (
                    message.content ? (
                      <div className="chat-markdown">
                        <ReactMarkdown remarkPlugins={[remarkGfm]} components={markdownComponents}>
                          {message.content}
                        </ReactMarkdown>
                      </div>
                    ) : (
                      <span className="chat-typing" aria-label="AI is typing">
                        <i /><i /><i />
                      </span>
                    )
                  ) : (
                    <p className="chat-user-text">{message.content}</p>
                  )}

                  {message.role === 'assistant' && message.content && !message.pending && (
                    <button
                      type="button"
                      className="chat-copy-btn"
                      onClick={() => copyMessage(message.id, message.content)}
                      title="Copy response"
                    >
                      <Icon name={copiedId === message.id ? 'check' : 'copy'} size={14} />
                      {copiedId === message.id ? 'Copied' : 'Copy'}
                    </button>
                  )}
                </div>
              </article>
            ))}

            {!hasUserMessages && (
              <div className="chat-suggestions">
                <p className="chat-suggestions-label">Try asking</p>
                {SUGGESTED_PROMPTS.map((prompt) => (
                  <button
                    key={prompt}
                    type="button"
                    className="chat-suggestion"
                    onClick={() => sendMessage(prompt)}
                    disabled={busy}
                  >
                    <Icon name="sparkles" size={14} /> {prompt}
                  </button>
                ))}
              </div>
            )}
          </div>

          {error && (
            <div className="chat-error" role="alert">
              <Icon name="alert" size={16} />
              <span>{error}</span>
            </div>
          )}

          <form className="chat-composer" onSubmit={handleSubmit}>
            <textarea
              ref={textareaRef}
              value={input}
              onChange={(event) => setInput(event.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Ask me anything..."
              aria-label="Message the AI assistant"
              rows={1}
              maxLength={4000}
              disabled={busy}
            />
            <button
              type="submit"
              className="chat-send-btn"
              disabled={busy || !input.trim()}
              aria-label="Send message"
              title="Send message"
            >
              <Icon name="send" size={18} />
            </button>
          </form>

          <footer className="chat-footer">
            <span>AI-generated answers can contain mistakes. Verify important details.</span>
            <button
              type="button"
              onClick={resetConversation}
              disabled={busy}
            >
              <Icon name="trash" size={13} /> Clear
            </button>
          </footer>
        </section>
      )}

      <button
        type="button"
        className={`chat-fab${open ? ' open' : ''}`}
        onClick={() => setOpen((current) => !current)}
        aria-label={open ? 'Close AI assistant' : 'Open AI assistant'}
        aria-expanded={open}
        title={open ? 'Close AI assistant' : 'Open AI assistant'}
      >
        <Icon name={open ? 'x-circle' : 'bot'} size={24} />
        {!open && <span className="chat-fab-pulse" aria-hidden="true" />}
      </button>
    </div>
  );
}
