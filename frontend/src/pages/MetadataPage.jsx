import { useState } from 'react'
import { getMetadata } from '../api'

function MetadataPage() {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function loadMetadata() {
    const docId = localStorage.getItem('doc_id')
    if (!docId) {
      setError('No document found. Upload a PDF first.')
      return
    }

    setLoading(true)
    setError('')

    try {
      const result = await getMetadata(docId)
      setData(result)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <h2>Metadata Extraction</h2>
      <p>View document category, title, keywords, and extracted entities.</p>

      <button onClick={loadMetadata} disabled={loading}>
        {loading ? 'Loading...' : 'Load Metadata'}
      </button>

      {error && <p className="error">{error}</p>}

      {data && (
        <div className="card">
          <p><strong>File:</strong> {data.filename}</p>
          <p><strong>Category:</strong> {data.classification?.category}</p>
          <p><strong>Confidence:</strong> {data.classification?.confidence}</p>
          <p><strong>Title:</strong> {data.metadata?.title}</p>
          <p><strong>Keywords:</strong> {data.metadata?.keywords?.join(', ')}</p>

          <h4>Entities</h4>
          <ul>
            <li>Emails: {(data.metadata?.entities?.emails || []).join(', ') || 'None'}</li>
            <li>Dates: {(data.metadata?.entities?.dates || []).join(', ') || 'None'}</li>
            <li>Phones: {(data.metadata?.entities?.phones || []).join(', ') || 'None'}</li>
            <li>Amounts: {(data.metadata?.entities?.amounts || []).join(', ') || 'None'}</li>
          </ul>
        </div>
      )}
    </div>
  )
}

export default MetadataPage
