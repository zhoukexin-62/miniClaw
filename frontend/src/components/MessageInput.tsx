import React, { useState, useRef, KeyboardEvent } from 'react'
import { useChat } from '../context/ChatContext'

export default function MessageInput() {
  const [text, setText] = useState('')
  const { sendMessage, isLoading } = useChat()
  const textareaRef = useRef<HTMLTextAreaElement>(null)

  const handleSend = async () => {
    const trimmed = text.trim()
    if (!trimmed || isLoading) return
    setText('')
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto'
    }
    await sendMessage(trimmed)
  }

  const handleKeyDown = (e: KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  const handleInput = () => {
    const el = textareaRef.current
    if (el) {
      el.style.height = 'auto'
      el.style.height = `${Math.min(el.scrollHeight, 160)}px`
    }
  }

  return (
    <div style={styles.container}>
      <div style={styles.inputWrapper}>
        <textarea
          ref={textareaRef}
          value={text}
          onChange={(e) => setText(e.target.value)}
          onKeyDown={handleKeyDown}
          onInput={handleInput}
          placeholder="输入消息... (Enter 发送, Shift+Enter 换行)"
          disabled={isLoading}
          rows={1}
          style={styles.textarea}
        />
        <button
          onClick={handleSend}
          disabled={!text.trim() || isLoading}
          style={{
            ...styles.sendBtn,
            ...(!text.trim() || isLoading ? styles.sendBtnDisabled : {}),
          }}
        >
          {isLoading ? '⏳' : '➤'}
        </button>
      </div>
      <p style={styles.hint}>Enter 发送 · Shift+Enter 换行</p>
    </div>
  )
}

const styles: Record<string, React.CSSProperties> = {
  container: {
    padding: '12px 20px 16px',
    borderTop: '1px solid #0f3460',
    backgroundColor: '#1a1a2e',
  },
  inputWrapper: {
    display: 'flex',
    gap: '8px',
    alignItems: 'flex-end',
    backgroundColor: '#16213e',
    borderRadius: '12px',
    padding: '8px 12px',
    border: '1px solid #0f3460',
  },
  textarea: {
    flex: 1,
    background: 'transparent',
    border: 'none',
    outline: 'none',
    color: '#e0e0e0',
    fontSize: '14px',
    lineHeight: '1.6',
    resize: 'none',
    fontFamily: 'inherit',
    maxHeight: '160px',
    overflowY: 'auto',
  },
  sendBtn: {
    background: '#533483',
    color: '#fff',
    border: 'none',
    borderRadius: '8px',
    width: '36px',
    height: '36px',
    cursor: 'pointer',
    fontSize: '16px',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    flexShrink: 0,
    transition: 'background 0.2s',
  },
  sendBtnDisabled: {
    background: '#2d2d4e',
    cursor: 'not-allowed',
    opacity: 0.5,
  },
  hint: {
    fontSize: '11px',
    color: '#4a5568',
    marginTop: '6px',
    textAlign: 'center',
  },
}
