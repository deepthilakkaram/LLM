// import { useState } from "react";
// import { sendPrompt } from "../api/api";

// function Chat() {
//   const [prompt, setPrompt] =
//     useState("");

//   const [response, setResponse] =
//     useState("");

//   const [loading, setLoading] =
//     useState(false);

//   async function handleSend() {
//     setLoading(true);

//     try {
//       const data =
//         await sendPrompt(prompt);

//       setResponse(data.response);
//     } catch (error) {
//       alert(error instanceof Error ? error.message : "Request failed");
//     }

//     setLoading(false);
//   }

//   return (
//     <div>
//       <h2>Chat</h2>

//       <textarea
//         rows={6}
//         cols={60}
//         value={prompt}
//         onChange={(e) =>
//           setPrompt(e.target.value)
//         }
//       />

//       <br />
//       <br />

//       <button
//         onClick={handleSend}
//       >
//         {loading
//           ? "Loading..."
//           : "Send"}
//       </button>

//       <hr />

//       <h3>Response</h3>

//       <p>{response}</p>
//     </div>
//   );
// }

// export default Chat;


import { useState } from "react";
import { sendPrompt } from "../api/api";

function Chat() {
  const [prompt, setPrompt] = useState("");
  const [response, setResponse] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleSend() {
    if (!prompt.trim()) return;

    setLoading(true);
    setError("");

    try {
      const data = await sendPrompt(prompt);
      setResponse(data.response);
    } catch (err) {
      const message = err instanceof Error ? err.message : "Request failed";
      setError(message);
      alert(message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={styles.container}>
      <h2>💬 Chat with LLM Gateway</h2>

      <textarea
        style={styles.textarea}
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
        placeholder="Type your prompt..."
      />

      <button style={styles.button} onClick={handleSend}>
        {loading ? "Generating..." : "Send"}
      </button>

      <div style={styles.responseBox}>
        <h3>Response</h3>
        {error && <p style={styles.error}>{error}</p>}
        <p>{response}</p>
      </div>
    </div>
  );
}

const styles: any = {
  container: {
    padding: "20px",
    flex: 1,
  },
  textarea: {
    width: "100%",
    height: "120px",
    padding: "10px",
    marginTop: "10px",
  },
  button: {
    marginTop: "10px",
    padding: "10px 20px",
    background: "#3b82f6",
    color: "white",
    border: "none",
    borderRadius: "6px",
  },
  responseBox: {
    marginTop: "20px",
    padding: "15px",
    background: "#f3f4f6",
    borderRadius: "10px",
  },
  error: {
    color: "#b91c1c",
    fontWeight: 600,
  },
};

export default Chat;
