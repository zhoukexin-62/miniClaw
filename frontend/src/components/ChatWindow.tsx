import React, { useEffect, useRef } from 'react'
import { useChat } from '../context/ChatContext'

export default function ChatWindow() {
  const { currentSession, isLoading } = useChat()
  const bottomRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [currentSession?.messages, isLoading])

  const messages = currentSession?.messages ?? []

  return (
    <div style={styles.container}>
      {messages.length === 0 ? (
        <div style={styles.empty}>
          <div style={styles.emptyIcon}>🐾</div>
          <p style={styles.emptyText}>你好！我是 miniClaw，有什么可以帮助你？</p>
        </div>
      ) : (
        messages.map((msg) => (
          <div
            key={msg.id}
            style={{
              ...styles.messageRow,
              justifyContent: msg.role === 'user' ? 'flex-end' : 'flex-start',
            }}
          >
            {msg.role === 'assistant' && (
              <div style={styles.avatar}>🐾</div>
            )}
            <div
              style={{
                ...styles.bubble,
                ...(msg.role === 'user' ? styles.userBubble : styles.aiBubble),
              }}
            >
              <pre style={styles.messageText}>{msg.content}</pre>
              <span style={styles.timestamp}>
                {msg.timestamp.toLocaleTimeString('zh-CN', {
                  hour: '2-digit',
                  minute: '2-digit',
                })}
              </span>
            </div>
            {msg.role === 'user' && (
              <div style={styles.userAvatar}>🧑</div>
            )}
          </div>
        ))
      )}
      {isLoading && (
        <div style={{ ...styles.messageRow, justifyContent: 'flex-start' }}>
          <div style={styles.avatar}>🐾</div>
          <div style={{ ...styles.bubble, ...styles.aiBubble }}>
            <span style={styles.typing}>思考中...</span>
          </div>
        </div>
      )}
      <div ref={bottomRef} />
    </div>
  )
}

const styles: Record<string, React.CSSProperties> = {
  container: {
    flex: 1,
    overflowY: 'auto',
    padding: '20px',
    display: 'flex',
    flexDirection: 'column',
    gap: '12px',
  },
  empty: {
    flex: 1,
    display: 'flex',
    flexDirection: 'column',
    alignItems: 'center',
    justifyContent: 'center',
    gap: '16px',
    opacity: 0.6,
  },
  emptyIcon: {
    fontSize: '64px',
  },
  emptyText: {
    fontSize: '18px',
    color: '#a0aec0',
  },
  messageRow: {
    display: 'flex',
    alignItems: 'flex-end',
    gap: '8px',
  },
  avatar: {
    fontSize: '28px',
    flexShrink: 0,
  },
  userAvatar: {
    fontSize: '28px',
    flexShrink: 0,
  },
  bubble: {
    maxWidth: '70%',
    borderRadius: '16px',
    padding: '10px 14px',
    display: 'flex',
    flexDirection: 'column',
    gap: '4px',
  },
  userBubble: {
    backgroundColor: '#533483',
    color: '#fff',
    borderBottomRightRadius: '4px',
  },
  aiBubble: {
    backgroundColor: '#16213e',
    color: '#e0e0e0',
    borderBottomLeftRadius: '4px',
  },
  messageText: {
    whiteSpace: 'pre-wrap',
    wordBreak: 'break-word',
    fontFamily: 'inherit',
    fontSize: '14px',
    lineHeight: '1.6',
    margin: 0,
  },
  timestamp: {
    fontSize: '11px',
    opacity: 0.6,
    alignSelf: 'flex-end',
  },
  typing: {
    fontSize: '14px',
    opacity: 0.7,
    fontStyle: 'italic',
  },
}
