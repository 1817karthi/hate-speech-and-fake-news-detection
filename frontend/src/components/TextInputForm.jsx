import { useState } from "react";
import "./TextInputForm.css";

export default function TextInputForm({ onSubmit, loading }) {
  const [text, setText] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!text.trim()) return;
    onSubmit(text);
  };

  return (
    <form onSubmit={handleSubmit} className="text-input-form">
      <div className="textarea-wrapper">
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Paste a social media post, news article, or any text content here to analyze for hate speech and fake news..."
          rows={6}
          className="text-input"
          disabled={loading}
        />
        <div className="char-count">
          {text.length} characters
        </div>
      </div>
      <button 
        type="submit" 
        disabled={loading || !text.trim()} 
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
            Analyze Text
          </>
        )}
      </button>
    </form>
  );
}
