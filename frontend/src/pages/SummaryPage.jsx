import { useState } from 'react'
import { getSummary } from '../api'

function SummaryPage() {
  const [summary, setSummary] = useState('')
  const [filename, setFilename] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function loadSummary() {
    const docId = localStorage.getItem('doc_id')
    if (!docId) {
      setError('No document found. Upload a PDF first.')
      return
    }

    setLoading(true)
    setError('')

    try {
      const data = await getSummary(docId)
      setSummary(data.summary)
      setFilename(data.filename)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <h2>Document Summary</h2>
      <p>Generate and view an AI summary of the uploaded document.</p>

      <button onClick={loadSummary} disabled={loading}>
        {loading ? 'Loading...' : 'Load Summary'}
      </button>

      {error && <p className="error">{error}</p>}

      {filename && (
        <div className="card">
          <strong>File:</strong> {filename}
          <pre style={{ whiteSpace: 'pre-wrap' }}>{summary}</pre>
        </div>
      )}
    </div>
  )
}

export default SummaryPage
