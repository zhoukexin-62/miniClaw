import { ChatProvider } from './context/ChatContext'
import Sidebar from './components/Sidebar'
import ChatWindow from './components/ChatWindow'
import MessageInput from './components/MessageInput'

export default function App() {
  return (
    <ChatProvider>
      <div style={{ display: 'flex', height: '100vh' }}>
        <Sidebar />
        <div style={{ flex: 1, display: 'flex', flexDirection: 'column', overflow: 'hidden' }}>
          <ChatWindow />
          <MessageInput />
        </div>
      </div>
    </ChatProvider>
  )
}
