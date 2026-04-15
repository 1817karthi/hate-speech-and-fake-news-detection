import { useState } from "react";
import TextInputForm from "./components/TextInputForm.jsx";
import PredictionResult from "./components/PredictionResult.jsx";
import { predict } from "./api/client.js";
import "./App.css";

export default function App() {
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState([]);
  const [error, setError] = useState(null);

  const handleSubmit = async (texts) => {
    setLoading(true);
    setError(null);
    try {
      console.log("Submitting texts:", texts);
      const data = await predict(texts);
      console.log("Received data:", data);
      if (data && data.results && data.results.length > 0) {
        setResults(data.results);
      } else {
        setResults([]);
        setError("Backend returned empty response. Check backend console for errors.");
      }
    } catch (e) {
      console.error("Prediction error:", e);
      let errorMsg = `Failed to get prediction: ${e.message || "Unknown error"}`;
      
      if (e.message.includes("Failed to fetch") || e.message.includes("NetworkError")) {
        errorMsg = `Cannot connect to backend. Please check:
        1. Backend is running (check Backend API Server window)
        2. Backend is on http://localhost:8000
        3. No firewall is blocking the connection
        
        Open http://localhost:8000/health in your browser to test.`;
      }
      
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <div className="header-content">
          <h1 className="app-title">
            <span className="title-icon">🛡️</span>
            Graph-Augmented NLU Detection System
          </h1>
          <p className="app-subtitle">
            Advanced AI-powered detection for Hate Speech & Fake News
          </p>
        </div>
      </header>

      <main className="app-main">
        <div className="content-wrapper">
          <section className="input-section">
            <div className="section-header">
              <h2>Text Analysis</h2>
              <p>Enter social media posts, news articles, or any text content to analyze</p>
            </div>
            <TextInputForm onSubmit={handleSubmit} loading={loading} />
            {error && (
              <div className="error-message">
                <span className="error-icon">⚠️</span>
                <div className="error-text">{error}</div>
              </div>
            )}
          </section>

          {results.length > 0 && (
            <section className="results-section">
              {results.map((item, idx) => (
                <PredictionResult key={`${idx}-${item.text.slice(0, 12)}`} result={item} index={idx + 1} />
              ))}
            </section>
          )}
        </div>
      </main>

      <footer className="app-footer">
        <p>Powered by Graph Neural Networks &amp; Transformer Models</p>
        <p className="footer-note">Multi-task classification with {'>'}98% accuracy</p>
      </footer>
    </div>
  );
}
