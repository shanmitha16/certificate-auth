import { useState } from "react";
import API from "../api";

export default function Upload() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);

  const handleUpload = async () => {
    const formData = new FormData();
    formData.append("file", file);
    const res = await API.post("/upload", formData);
    setResult(res.data);
  };

  return (
    <div className="p-6">
      <h2 className="text-lg font-bold mb-4">Upload Certificate</h2>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload} className="ml-2 bg-blue-500 text-white px-3 py-1 rounded">
        Upload
      </button>
      {result && (
        <div className="mt-4 border p-4 rounded">
          <p><b>File:</b> {result.filename}</p>
          <p><b>Verdict:</b> {result.analysis.verdict}</p>
          <p><b>Confidence:</b> {result.analysis.confidence}</p>
        </div>
      )}
    </div>
  );
}
