import { useState } from 'react'
import { getAnalytics } from '../api'

function AnalyticsPage() {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function loadAnalytics() {
    const docId = localStorage.getItem('doc_id')
    if (!docId) {
      setError('No document found. Upload a PDF first.')
      return
    }

    setLoading(true)
    setError('')

    try {
      const result = await getAnalytics(docId)
      setData(result)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <h2>Document Analytics</h2>
      <p>Basic stats like pages, word count, and keyword frequency.</p>

      <button onClick={loadAnalytics} disabled={loading}>
        {loading ? 'Loading...' : 'Load Analytics'}
      </button>

      {error && <p className="error">{error}</p>}

      {data && (
        <div className="card">
          <p><strong>File:</strong> {data.filename}</p>
          <p><strong>Pages:</strong> {data.analytics?.pages}</p>
          <p><strong>Word Count:</strong> {data.analytics?.word_count}</p>
          <p><strong>Character Count:</strong> {data.analytics?.char_count}</p>
          <p><strong>Chunks Indexed:</strong> {data.chunk_count}</p>

          <h4>Top Keywords</h4>
          <ul>
            {(data.analytics?.keyword_counts || []).map((item) => (
              <li key={item.word}>{item.word}: {item.count}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}

export default AnalyticsPage
