const API_BASE = 'http://127.0.0.1:8000/api'

export async function uploadPdf(file) {
  const formData = new FormData()
  formData.append('file', file)

  const res = await fetch(`${API_BASE}/upload`, {
    method: 'POST',
    body: formData,
  })
  if (!res.ok) throw new Error(await res.text())
  return res.json()
}

export async function getSummary(docId) {
  const res = await fetch(`${API_BASE}/summary/${docId}`)
  if (!res.ok) throw new Error(await res.text())
  return res.json()
}

export async function getMetadata(docId) {
  const res = await fetch(`${API_BASE}/metadata/${docId}`)
  if (!res.ok) throw new Error(await res.text())
  return res.json()
}

export async function getAnalytics(docId) {
  const res = await fetch(`${API_BASE}/analytics/${docId}`)
  if (!res.ok) throw new Error(await res.text())
  return res.json()
}

export async function chat(docId, question) {
  const res = await fetch(`${API_BASE}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ doc_id: docId, question }),
  })
  if (!res.ok) throw new Error(await res.text())
  return res.json()
}

export async function search(docId, query, topK = 5) {
  const res = await fetch(`${API_BASE}/search`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ doc_id: docId, query, top_k: topK }),
  })
  if (!res.ok) throw new Error(await res.text())
  return res.json()
}
