import React, { createContext, useContext, useState, useCallback } from 'react'
import { v4 as uuidv4 } from 'uuid'

export interface Message {
  id: string
  role: 'user' | 'assistant'
  content: string
  timestamp: Date
}

export interface Session {
  id: string
  title: string
  messages: Message[]
  createdAt: Date
}

interface ChatContextType {
  sessions: Session[]
  currentSessionId: string
  currentSession: Session | undefined
  createSession: () => void
  selectSession: (id: string) => void
  deleteSession: (id: string) => void
  sendMessage: (content: string) => Promise<void>
  clearCurrentSession: () => Promise<void>
  isLoading: boolean
}

const ChatContext = createContext<ChatContextType | undefined>(undefined)

const API_BASE = '/api'

export function ChatProvider({ children }: { children: React.ReactNode }) {
  const [sessions, setSessions] = useState<Session[]>(() => {
    const initialSession: Session = {
      id: uuidv4(),
      title: '新对话',
      messages: [],
      createdAt: new Date(),
    }
    return [initialSession]
  })
  const [currentSessionId, setCurrentSessionId] = useState<string>(
    () => sessions[0]?.id ?? ''
  )
  const [isLoading, setIsLoading] = useState(false)

  const currentSession = sessions.find((s) => s.id === currentSessionId)

  const createSession = useCallback(() => {
    const newSession: Session = {
      id: uuidv4(),
      title: '新对话',
      messages: [],
      createdAt: new Date(),
    }
    setSessions((prev) => [newSession, ...prev])
    setCurrentSessionId(newSession.id)
  }, [])

  const selectSession = useCallback((id: string) => {
    setCurrentSessionId(id)
  }, [])

  const deleteSession = useCallback(
    async (id: string) => {
      try {
        await fetch(`${API_BASE}/clear`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ session_id: id }),
        })
      } catch (_) {
        // ignore errors when deleting
      }
      setSessions((prev) => {
        const remaining = prev.filter((s) => s.id !== id)
        if (remaining.length === 0) {
          const newSession: Session = {
            id: uuidv4(),
            title: '新对话',
            messages: [],
            createdAt: new Date(),
          }
          setCurrentSessionId(newSession.id)
          return [newSession]
        }
        if (currentSessionId === id) {
          setCurrentSessionId(remaining[0].id)
        }
        return remaining
      })
    },
    [currentSessionId]
  )

  const sendMessage = useCallback(
    async (content: string) => {
      if (!currentSessionId || isLoading) return

      const userMessage: Message = {
        id: uuidv4(),
        role: 'user',
        content,
        timestamp: new Date(),
      }

      setSessions((prev) =>
        prev.map((s) => {
          if (s.id !== currentSessionId) return s
          const updatedMessages = [...s.messages, userMessage]
          return {
            ...s,
            title: s.messages.length === 0 ? content.slice(0, 30) : s.title,
            messages: updatedMessages,
          }
        })
      )

      setIsLoading(true)
      try {
        const res = await fetch(`${API_BASE}/chat`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ session_id: currentSessionId, message: content }),
        })
        const data = await res.json()
        const assistantMessage: Message = {
          id: uuidv4(),
          role: 'assistant',
          content: data.response ?? data.detail ?? 'Error: No response',
          timestamp: new Date(),
        }
        setSessions((prev) =>
          prev.map((s) =>
            s.id === currentSessionId
              ? { ...s, messages: [...s.messages, assistantMessage] }
              : s
          )
        )
      } catch (err) {
        const errMessage: Message = {
          id: uuidv4(),
          role: 'assistant',
          content: `网络错误: ${String(err)}`,
          timestamp: new Date(),
        }
        setSessions((prev) =>
          prev.map((s) =>
            s.id === currentSessionId
              ? { ...s, messages: [...s.messages, errMessage] }
              : s
          )
        )
      } finally {
        setIsLoading(false)
      }
    },
    [currentSessionId, isLoading]
  )

  const clearCurrentSession = useCallback(async () => {
    if (!currentSessionId) return
    try {
      await fetch(`${API_BASE}/clear`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ session_id: currentSessionId }),
      })
    } catch (_) {
      // ignore
    }
    setSessions((prev) =>
      prev.map((s) =>
        s.id === currentSessionId ? { ...s, messages: [] } : s
      )
    )
  }, [currentSessionId])

  return (
    <ChatContext.Provider
      value={{
        sessions,
        currentSessionId,
        currentSession,
        createSession,
        selectSession,
        deleteSession,
        sendMessage,
        clearCurrentSession,
        isLoading,
      }}
    >
      {children}
    </ChatContext.Provider>
  )
}

export function useChat() {
  const ctx = useContext(ChatContext)
  if (!ctx) throw new Error('useChat must be used within ChatProvider')
  return ctx
}
