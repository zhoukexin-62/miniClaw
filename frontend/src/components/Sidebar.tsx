import React from 'react'
import { useChat } from '../context/ChatContext'

export default function Sidebar() {
  const {
    sessions,
    currentSessionId,
    createSession,
    selectSession,
    deleteSession,
    clearCurrentSession,
  } = useChat()

  return (
    <div style={styles.sidebar}>
      <div style={styles.header}>
        <span style={styles.logo}>🐾 miniClaw</span>
      </div>

      <button onClick={createSession} style={styles.newChatBtn}>
        + 新对话
      </button>

      <div style={styles.sessionList}>
        {sessions.map((session) => (
          <div
            key={session.id}
            onClick={() => selectSession(session.id)}
            style={{
              ...styles.sessionItem,
              ...(session.id === currentSessionId ? styles.sessionItemActive : {}),
            }}
          >
            <span style={styles.sessionTitle}>{session.title}</span>
            <button
              onClick={(e) => {
                e.stopPropagation()
                deleteSession(session.id)
              }}
              style={styles.deleteBtn}
              title="删除对话"
            >
              ✕
            </button>
          </div>
        ))}
      </div>

      <div style={styles.footer}>
        <button onClick={clearCurrentSession} style={styles.clearBtn}>
          🗑 清除当前对话
        </button>
      </div>
    </div>
  )
}

const styles: Record<string, React.CSSProperties> = {
  sidebar: {
    width: '240px',
    flexShrink: 0,
    backgroundColor: '#16213e',
    borderRight: '1px solid #0f3460',
    display: 'flex',
    flexDirection: 'column',
    height: '100vh',
  },
  header: {
    padding: '20px 16px',
    borderBottom: '1px solid #0f3460',
  },
  logo: {
    fontSize: '18px',
    fontWeight: 700,
    color: '#e0e0e0',
  },
  newChatBtn: {
    margin: '12px 12px 8px',
    padding: '10px',
    backgroundColor: '#533483',
    color: '#fff',
    border: 'none',
    borderRadius: '8px',
    cursor: 'pointer',
    fontSize: '14px',
    fontWeight: 500,
  },
  sessionList: {
    flex: 1,
    overflowY: 'auto',
    padding: '4px 8px',
  },
  sessionItem: {
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'space-between',
    padding: '10px 10px',
    borderRadius: '8px',
    cursor: 'pointer',
    marginBottom: '2px',
    transition: 'background 0.15s',
  },
  sessionItemActive: {
    backgroundColor: '#0f3460',
  },
  sessionTitle: {
    fontSize: '13px',
    color: '#c0c0c0',
    overflow: 'hidden',
    textOverflow: 'ellipsis',
    whiteSpace: 'nowrap',
    flex: 1,
  },
  deleteBtn: {
    background: 'transparent',
    border: 'none',
    color: '#4a5568',
    cursor: 'pointer',
    fontSize: '12px',
    padding: '2px 4px',
    borderRadius: '4px',
    flexShrink: 0,
    marginLeft: '4px',
  },
  footer: {
    padding: '12px',
    borderTop: '1px solid #0f3460',
  },
  clearBtn: {
    width: '100%',
    padding: '8px',
    backgroundColor: 'transparent',
    color: '#718096',
    border: '1px solid #2d3748',
    borderRadius: '6px',
    cursor: 'pointer',
    fontSize: '12px',
  },
}
