type Props = {
  page: string;
  setPage: (page: string) => void;
};

function Sidebar({ page, setPage }: Props) {
  return (
    <div style={styles.sidebar}>
      <h2 style={{ color: "white" }}>LLM Gateway</h2>

      <button
        style={page === "chat" ? styles.activeBtn : styles.btn}
        onClick={() => setPage("chat")}
      >
        💬 Chat
      </button>

      <button
        style={page === "dashboard" ? styles.activeBtn : styles.btn}
        onClick={() => setPage("dashboard")}
      >
        📊 Dashboard
      </button>

      <button
        style={styles.logoutBtn}
        onClick={() => {
          localStorage.removeItem("token");
          window.dispatchEvent(new Event("auth:logout"));
        }}
      >
        🚪 Logout
      </button>
    </div>
  );
}

const styles: any = {
  sidebar: {
    width: "220px",
    height: "100vh",
    background: "#111827",
    padding: "20px",
    display: "flex",
    flexDirection: "column",
    gap: "10px",
  },
  btn: {
    padding: "10px",
    border: "none",
    background: "#1f2937",
    color: "white",
    cursor: "pointer",
    borderRadius: "6px",
  },
  activeBtn: {
    padding: "10px",
    border: "none",
    background: "#3b82f6",
    color: "white",
    cursor: "pointer",
    borderRadius: "6px",
  },
  logoutBtn: {
    marginTop: "auto",
    padding: "10px",
    background: "#ef4444",
    color: "white",
    border: "none",
    borderRadius: "6px",
  },
};

export default Sidebar;