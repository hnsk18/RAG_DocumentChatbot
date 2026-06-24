import { useState } from 'react'
import { chat, search } from '../api'

function ChatPage() {
  const [question, setQuestion] = useState('')
  const [searchQuery, setSearchQuery] = useState('')
  const [answer, setAnswer] = useState('')
  const [sources, setSources] = useState([])
  const [searchResults, setSearchResults] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const docId = localStorage.getItem('doc_id')

  async function handleChat() {
    if (!docId) {
      setError('No document found. Upload a PDF first.')
      return
    }
    if (!question.trim()) return

    setLoading(true)
    setError('')

    try {
      const result = await chat(docId, question)
      setAnswer(result.answer)
      setSources(result.sources || [])
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  async function handleSearch() {
    if (!docId) {
      setError('No document found. Upload a PDF first.')
      return
    }
    if (!searchQuery.trim()) return

    setLoading(true)
    setError('')

    try {
      const result = await search(docId, searchQuery)
      setSearchResults(result.results || [])
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <h2>Chat & Semantic Search</h2>
      <p>Ask questions about the document or search relevant chunks.</p>

      <h3>Question Answering (RAG)</h3>
      <textarea
        rows="3"
        placeholder="Ask a question from the document..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />
      <button onClick={handleChat} disabled={loading} style={{ marginTop: '8px' }}>
        {loading ? 'Thinking...' : 'Ask'}
      </button>

      {answer && (
        <div className="card">
          <h4>Answer</h4>
          <p>{answer}</p>
          {sources.length > 0 && (
            <>
              <h4>Retrieved Context</h4>
              <ul>
                {sources.map((s, i) => (
                  <li key={i}>{s}...</li>
                ))}
              </ul>
            </>
          )}
        </div>
      )}

      <hr style={{ margin: '20px 0' }} />

      <h3>Semantic Chunk Search</h3>
      <input
        type="text"
        placeholder="Search semantically in document..."
        value={searchQuery}
        onChange={(e) => setSearchQuery(e.target.value)}
      />
      <button onClick={handleSearch} disabled={loading} style={{ marginTop: '8px' }}>
        {loading ? 'Searching...' : 'Search'}
      </button>

      {searchResults.length > 0 && (
        <div className="card">
          <h4>Search Results</h4>
          <ul>
            {searchResults.map((item, i) => (
              <li key={i}>
                <strong>Score:</strong> {item.score.toFixed(4)}<br />
                {item.text}
              </li>
            ))}
          </ul>
        </div>
      )}

      {error && <p className="error">{error}</p>}
    </div>
  )
}

export default ChatPage
