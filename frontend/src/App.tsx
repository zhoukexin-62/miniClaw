import { ChatProvider } from './context/ChatContext';
import ChatWindow from './components/ChatWindow';
import Sidebar from './components/Sidebar';
import MessageInput from './components/MessageInput';

function App() {
  return (
    <ChatProvider>
      <div className="app">
        <header className="header">
          <h1>
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M12 2L2 7l10 5 10-5-10-5z" />
              <path d="M2 17l10 5 10-5" />
              <path d="M2 12l10 5 10-5" />
            </svg>
            miniClaw
          </h1>
        </header>
        <main className="main-content">
          <Sidebar />
          <div className="chat-container">
            <ChatWindow />
            <MessageInput />
          </div>
        </main>
      </div>
    </ChatProvider>
  );
}

export default App;
