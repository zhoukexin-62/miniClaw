import { useEffect, useRef } from 'react';
import { useChat } from '../context/ChatContext';

export default function ChatWindow() {
  const { messages, isLoading, error } = useChat();
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isLoading]);

  return (
    <div className="chat-window">
      {messages.length === 0 && !isLoading && (
        <div className="empty-state">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
            <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" />
          </svg>
          <p>Start a conversation with miniClaw</p>
        </div>
      )}

      {messages.map((message) => (
        <div
          key={message.id}
          className={`message ${message.role === 'user' ? 'user' : 'ai'}`}
        >
          <div className="message-header">
            {message.role === 'user' ? 'You' : 'miniClaw'}
          </div>
          <div className="message-content">{message.content}</div>
        </div>
      ))}

      {isLoading && (
        <div className="message ai">
          <div className="message-header">miniClaw</div>
          <div className="loading">
            <div className="loading-dots">
              <span></span>
              <span></span>
              <span></span>
            </div>
            <span>Thinking...</span>
          </div>
        </div>
      )}

      {error && (
        <div className="error-message">
          Error: {error}
        </div>
      )}

      <div ref={messagesEndRef} />
    </div>
  );
}
