import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import UploadPage from './pages/UploadPage'
import SummaryPage from './pages/SummaryPage'
import MetadataPage from './pages/MetadataPage'
import AnalyticsPage from './pages/AnalyticsPage'
import ChatPage from './pages/ChatPage'

function App() {
  return (
    <BrowserRouter>
      <div className="app">
        <header className="header">
          <h1>AI Document Intelligence</h1>
          <nav>
            <Link to="/">Upload</Link>
            <Link to="/summary">Summary</Link>
            <Link to="/metadata">Metadata</Link>
            <Link to="/analytics">Analytics</Link>
            <Link to="/chat">Chat</Link>
          </nav>
        </header>
        <main className="main">
          <Routes>
            <Route path="/" element={<UploadPage />} />
            <Route path="/summary" element={<SummaryPage />} />
            <Route path="/metadata" element={<MetadataPage />} />
            <Route path="/analytics" element={<AnalyticsPage />} />
            <Route path="/chat" element={<ChatPage />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}

export default App
