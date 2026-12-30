import { useState } from "react"

const MAX_FILE_SIZE_BYTES = 500 * 1024 * 1024

async function validateFile(file: File): Promise<string | null> {
  const name = file.name.toLowerCase()
  const size = file.size

  if (!name.endsWith(".las") && !name.endsWith(".laz")) {
    return "Only .las or .laz files are allowed"
  }

  if (size === 0) {
    return "File is empty"
  }

  if (size > MAX_FILE_SIZE_BYTES) {
    return "File is too large - max size is 500MB"
  }

  const header = await file.slice(0, 4).text()
  if (header !== "LASF") {
    return "This is not valid las or laz file"
  }

  return null
}

function App() {

  const [file, setFile] = useState<File | null>(null)
  const [error, setError] = useState<string | null>(null)

  async function handleFileChange(event: React.ChangeEvent<HTMLInputElement>) {
    const selectedFile = event.target.files?.[0] ?? null
    if (selectedFile === null) return

    const validationError = await validateFile(selectedFile)

    if (validationError) {
      setError(validationError)
      setFile(null)
      return
    }

    setError(null)
    setFile(selectedFile)
  }

  return (
    <>
      <h1>LiDAR viewer</h1>

      {!file && <input type="file" accept=".las,.laz" onChange={handleFileChange} />}

      {error && <p style={{ color: "red" }}>{error}</p>}

      {file && (
        <div>
          <p>Name: {file.name}</p>
          <p>Size: {(file.size / 1024).toFixed(2)} KB</p>
          <button onClick={() => setFile(null)}>Choose another file</button>
        </div>
      )}
    </>
  )
}

export default App