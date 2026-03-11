import { useChat } from '../context/ChatContext';

export default function Sidebar() {
  const { sessionId, setSessionId, clearHistory } = useChat();

  return (
    <aside className="sidebar">
      <h3>Sessions</h3>
      <div
        className={`session-item ${sessionId === 'default' ? 'active' : ''}`}
        onClick={() => setSessionId('default')}
      >
        Default Session
      </div>

      <div style={{ marginTop: '2rem' }}>
        <button
          className="btn btn-secondary"
          onClick={clearHistory}
          style={{ width: '100%' }}
        >
          Clear History
        </button>
      </div>
    </aside>
  );
}
