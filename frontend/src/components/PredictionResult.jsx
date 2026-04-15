import "./PredictionResult.css";

export default function PredictionResult({ result, index }) {
  if (!result) return null;

  const { text, hate_prob, fake_prob, hate_label, fake_label, explanation } = result;

  const getHateColor = (prob) => {
    if (prob >= 0.7) return "#dc2626"; // Red
    if (prob >= 0.5) return "#ea580c"; // Orange
    if (prob >= 0.3) return "#f59e0b"; // Yellow
    return "#10b981"; // Green
  };

  const getFakeColor = (prob) => {
    if (prob >= 0.7) return "#dc2626"; // Red
    if (prob >= 0.5) return "#ea580c"; // Orange
    if (prob >= 0.3) return "#f59e0b"; // Yellow
    return "#10b981"; // Green
  };

  const getHateIcon = (label) => {
    return label ? "🚫" : "✅";
  };

  const getFakeIcon = (label) => {
    return label ? "⚠️" : "✅";
  };

  const getHateLabel = (label, prob) => {
    if (label) {
      if (prob >= 0.7) return "HIGH RISK";
      if (prob >= 0.5) return "DETECTED";
      return "SUSPICIOUS";
    }
    return "SAFE";
  };

  const getFakeLabel = (label, prob) => {
    if (label) {
      if (prob >= 0.7) return "LIKELY FAKE";
      if (prob >= 0.5) return "SUSPICIOUS";
      return "POSSIBLY FAKE";
    }
    return "VERIFIED";
  };

  return (
    <div className="prediction-result">
      <div className="result-header">
        <h2>{index ? `Analysis Result #${index}` : "Analysis Results"}</h2>
        <p className="result-subtitle">AI-powered classification with confidence scores</p>
      </div>

      <div className="result-content">
        <div className="analyzed-text">
          <h3>Analyzed Text</h3>
          <div className="text-display">{text}</div>
        </div>

        <div className="predictions-grid">
          <div className="prediction-card hate-card">
            <div className="card-header">
              <div className="card-title">
                <span className="card-icon">{getHateIcon(hate_label)}</span>
                <span>Hate Speech Detection</span>
              </div>
              <div className={`status-badge ${hate_label ? "danger" : "safe"}`}>
                {getHateLabel(hate_label, hate_prob)}
              </div>
            </div>
            
            <div className="card-body">
              <div className="probability-display">
                <span className="probability-value">{(hate_prob * 100).toFixed(1)}%</span>
                <span className="probability-label">Confidence</span>
              </div>
              
              <div className="progress-bar-container">
                <div 
                  className="progress-bar"
                  style={{
                    width: `${hate_prob * 100}%`,
                    backgroundColor: getHateColor(hate_prob)
                  }}
                />
              </div>
              
              <div className="prediction-details">
                <div className="detail-item">
                  <span className="detail-label">Classification:</span>
                  <span className={`detail-value ${hate_label ? "danger" : "safe"}`}>
                    {hate_label ? "HATE SPEECH DETECTED" : "NO HATE SPEECH"}
                  </span>
                </div>
                <div className="detail-item">
                  <span className="detail-label">Risk Level:</span>
                  <span className={`detail-value risk-${hate_prob >= 0.7 ? "high" : hate_prob >= 0.5 ? "medium" : "low"}`}>
                    {hate_prob >= 0.7 ? "HIGH" : hate_prob >= 0.5 ? "MEDIUM" : "LOW"}
                  </span>
                </div>
              </div>
            </div>
          </div>

          <div className="prediction-card fake-card">
            <div className="card-header">
              <div className="card-title">
                <span className="card-icon">{getFakeIcon(fake_label)}</span>
                <span>Fake News Detection</span>
              </div>
              <div className={`status-badge ${fake_label ? "danger" : "safe"}`}>
                {getFakeLabel(fake_label, fake_prob)}
              </div>
            </div>
            
            <div className="card-body">
              <div className="probability-display">
                <span className="probability-value">{(fake_prob * 100).toFixed(1)}%</span>
                <span className="probability-label">Confidence</span>
              </div>
              
              <div className="progress-bar-container">
                <div 
                  className="progress-bar"
                  style={{
                    width: `${fake_prob * 100}%`,
                    backgroundColor: getFakeColor(fake_prob)
                  }}
                />
              </div>
              
              <div className="prediction-details">
                <div className="detail-item">
                  <span className="detail-label">Classification:</span>
                  <span className={`detail-value ${fake_label ? "danger" : "safe"}`}>
                    {fake_label ? "FAKE NEWS DETECTED" : "VERIFIED NEWS"}
                  </span>
                </div>
                <div className="detail-item">
                  <span className="detail-label">Reliability:</span>
                  <span className={`detail-value risk-${fake_prob >= 0.7 ? "high" : fake_prob >= 0.5 ? "medium" : "low"}`}>
                    {fake_prob >= 0.7 ? "LOW" : fake_prob >= 0.5 ? "MEDIUM" : "HIGH"}
                  </span>
                </div>
              </div>
            </div>
          </div>
        </div>

        {explanation && (explanation.important_tokens?.length > 0 || explanation.neighbors?.length > 0) && (
          <div className="explanation-section">
            <h3>Key Indicators</h3>
            {explanation.important_tokens && explanation.important_tokens.length > 0 && (
              <div className="explanation-item">
                <span className="explanation-label">Important Keywords:</span>
                <div className="keywords-list">
                  {explanation.important_tokens.map((token, idx) => (
                    <span key={idx} className="keyword-tag">{token}</span>
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
