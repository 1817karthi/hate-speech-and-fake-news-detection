import { useState } from "react";
import "./TextInputForm.css";

export default function TextInputForm({ onSubmit, loading }) {
  const [text, setText] = useState("");
  const [mode, setMode] = useState("text");
  const [postUrl, setPostUrl] = useState("");
  const [postContent, setPostContent] = useState("");
  const [csvRows, setCsvRows] = useState([]);
  const [csvError, setCsvError] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();

    if (mode === "text") {
      if (!text.trim()) return;
      onSubmit([text.trim()]);
      return;
    }

    if (mode === "url") {
      if (!postContent.trim()) return;
      const merged = postUrl.trim()
        ? `Post URL: ${postUrl.trim()}\n\nPost Content: ${postContent.trim()}`
        : postContent.trim();
      onSubmit([merged]);
      return;
    }

    if (mode === "csv") {
      if (!csvRows.length) return;
      onSubmit(csvRows);
    }
  };

  const handleCsvUpload = async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setCsvError("");

    try {
      const raw = await file.text();
      const lines = raw
        .split(/\r?\n/)
        .map((line) => line.trim())
        .filter(Boolean);

      if (!lines.length) {
        setCsvRows([]);
        setCsvError("CSV is empty.");
        return;
      }

      // Supports a one-column CSV where each row is a post text.
      // If header is present and equals 'text', it is ignored.
      const parsed = lines
        .map((line, idx) => {
          if (idx === 0 && /^text$/i.test(line.replace(/^"|"$/g, ""))) return null;
          return line.replace(/^"|"$/g, "");
        })
        .filter(Boolean);

      if (!parsed.length) {
        setCsvRows([]);
        setCsvError("No valid text rows found in CSV.");
        return;
      }

      setCsvRows(parsed);
    } catch {
      setCsvRows([]);
      setCsvError("Failed to read CSV file.");
    }
  };

  const canSubmit =
    !loading &&
    ((mode === "text" && !!text.trim()) ||
      (mode === "url" && !!postContent.trim()) ||
      (mode === "csv" && csvRows.length > 0));

  return (
    <form onSubmit={handleSubmit} className="text-input-form">
      <div style={{ marginBottom: "0.75rem", display: "flex", gap: "0.5rem", flexWrap: "wrap" }}>
        <button
          type="button"
          className="analyze-button"
          onClick={() => setMode("text")}
          disabled={loading}
          style={{ opacity: mode === "text" ? 1 : 0.75 }}
        >
          Single Text
        </button>
        <button
          type="button"
          className="analyze-button"
          onClick={() => setMode("url")}
          disabled={loading}
          style={{ opacity: mode === "url" ? 1 : 0.75 }}
        >
          Post URL + Content
        </button>
        <button
          type="button"
          className="analyze-button"
          onClick={() => setMode("csv")}
          disabled={loading}
          style={{ opacity: mode === "csv" ? 1 : 0.75 }}
        >
          CSV Bulk Upload
        </button>
      </div>

      <div className="textarea-wrapper">
        {mode === "text" && (
          <>
            <textarea
              value={text}
              onChange={(e) => setText(e.target.value)}
              placeholder="Paste social media post text or news content here..."
              rows={6}
              className="text-input"
              disabled={loading}
            />
            <div className="char-count">{text.length} characters</div>
          </>
        )}

        {mode === "url" && (
          <>
            <input
              type="url"
              value={postUrl}
              onChange={(e) => setPostUrl(e.target.value)}
              placeholder="Paste post URL (optional)"
              className="text-input"
              disabled={loading}
              style={{ minHeight: "42px", marginBottom: "0.6rem" }}
            />
            <textarea
              value={postContent}
              onChange={(e) => setPostContent(e.target.value)}
              placeholder="Paste the post content text (required)..."
              rows={5}
              className="text-input"
              disabled={loading}
            />
            <div className="char-count">{postContent.length} characters</div>
          </>
        )}

        {mode === "csv" && (
          <>
            <input
              type="file"
              accept=".csv,text/csv"
              onChange={handleCsvUpload}
              className="text-input"
              disabled={loading}
              style={{ minHeight: "42px" }}
            />
            <div className="char-count">
              {csvRows.length} row(s) ready for analysis
            </div>
            {csvError && <div style={{ color: "#dc2626", marginTop: "0.4rem" }}>{csvError}</div>}
          </>
        )}
      </div>
      <button 
        type="submit" 
        disabled={!canSubmit}
        className="analyze-button"
      >
        {loading ? (
          <>
            <span className="spinner"></span>
            Analyzing...
          </>
        ) : (
          <>
            <span className="button-icon">🔍</span>
            {mode === "csv" ? "Analyze CSV Rows" : "Analyze"}
          </>
        )}
      </button>
    </form>
  );
}
