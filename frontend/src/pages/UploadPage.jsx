import { useState } from 'react'
import { uploadPdf } from '../api'

function UploadPage() {
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  async function handleUpload() {
    if (!file) {
      setError('Please select a PDF file first.')
      return
    }

    setLoading(true)
    setError('')
    setMessage('')

    try {
      const result = await uploadPdf(file)
      localStorage.setItem('doc_id', result.doc_id)
      localStorage.setItem('filename', result.filename)
      setMessage(`Uploaded successfully! Document ID: ${result.doc_id}`)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <h2>Upload PDF</h2>
      <p>Upload a scanned or text PDF. The backend will run OCR, classification, metadata extraction, and indexing.</p>

      <input
        type="file"
        accept=".pdf"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <div style={{ marginTop: '12px' }}>
        <button onClick={handleUpload} disabled={loading}>
          {loading ? 'Processing...' : 'Upload & Process'}
        </button>
      </div>

      {message && <p className="success">{message}</p>}
      {error && <p className="error">{error}</p>}
    </div>
  )
}

export default UploadPage
