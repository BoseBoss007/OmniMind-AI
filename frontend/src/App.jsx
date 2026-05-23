import { useState } from "react";
import "./App.css";

function App() {

  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [pdf, setPdf] = useState(null);

  const [uploadMessage, setUploadMessage] = useState("");

  const [loading, setLoading] = useState(false);



  // -----------------------------------
  // Upload PDF
  // -----------------------------------
  const uploadPDF = async () => {

    if (!pdf) {

      alert("Please select a PDF");

      return;
    }

    const formData = new FormData();

    formData.append("file", pdf);

    try {

      setUploadMessage("Uploading PDF...");

      const response = await fetch(
        "http://127.0.0.1:8000/upload",
        {
          method: "POST",
          body: formData
        }
      );

      const data = await response.json();

      setUploadMessage(data.message);

    } catch (error) {

      console.log(error);

      setUploadMessage("Upload failed");
    }
  };



  // -----------------------------------
  // Ask Question
  // -----------------------------------
  const askQuestion = async () => {

    if (!question) return;

    try {

      setLoading(true);

      setAnswer("");

      const response = await fetch(
        `http://127.0.0.1:8000/ask?query=${question}`
      );

      const data = await response.json();

      setAnswer(data.answer);

    } catch (error) {

      console.log(error);

      setAnswer("Error getting response");

    } finally {

      setLoading(false);
    }
  };



  return (

    <div className="app">

      <h1>OmniMind AI</h1>



      {/* ---------------- PDF Upload ---------------- */}

      <div className="upload-section">

        <input
          type="file"
          accept=".pdf"
          onChange={(e) => setPdf(e.target.files[0])}
        />

        <button
          className="green-button"
          onClick={uploadPDF}
        >
          Upload PDF
        </button>

      </div>



      <p className="upload-message">
        {uploadMessage}
      </p>



      {/* ---------------- Ask Question ---------------- */}

      <div className="question-section">

        <input
          type="text"
          placeholder="Ask question from PDF..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
        />

        <button
          className="green-button"
          onClick={askQuestion}
        >
          Ask AI
        </button>

      </div>



      {/* ---------------- Loading ---------------- */}

      {loading && (

        <div className="loading-box">

          <p>Loading...</p>

        </div>
      )}



      {/* ---------------- Answer ---------------- */}

      {!loading && answer && (

        <div className="answer-box">

          <p>{answer}</p>

        </div>
      )}

    </div>
  );
}

export default App;