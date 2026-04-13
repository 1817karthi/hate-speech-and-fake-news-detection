// Use Vite proxy to avoid CORS issues
const API_BASE_URL = import.meta.env.VITE_API_URL || "/api";

export async function predict(texts) {
  try {
    console.log("Sending request to:", `${API_BASE_URL}/predict`);
    console.log("Texts:", texts);
    
    const res = await fetch(`${API_BASE_URL}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ texts }),
    });
    
    if (!res.ok) {
      const errorText = await res.text();
      console.error("Backend error:", errorText);
      throw new Error(`Request failed: ${res.status} ${errorText}`);
    }
    
    const data = await res.json();
    console.log("Received response:", data);
    return data;
  } catch (error) {
    console.error("API call failed:", error);
    console.error("Error details:", error.message);
    // If proxy fails, try direct connection as fallback
    if (API_BASE_URL === "/api") {
      console.log("Trying direct connection to http://localhost:8000");
      try {
        const res = await fetch("http://localhost:8000/predict", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ texts }),
        });
        if (res.ok) {
          return res.json();
        }
      } catch (fallbackError) {
        console.error("Fallback also failed:", fallbackError);
      }
    }
    throw error;
  }
}


