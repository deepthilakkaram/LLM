import { useState, useEffect } from "react";
import Login from "./components/login";
import Home from "./pages/home";
import Dashboard from "./pages/Dashboard";
import Grafana from "./pages/Grafana";
import { isValidToken } from "./api/api";

type Page = "chat" | "dashboard" | "grafana";

function App() {
  const [loggedIn, setLoggedIn] = useState(
    isValidToken(localStorage.getItem("token"))
  );

  const [page, setPage] = useState<Page>("chat");

  useEffect(() => {
    window.addEventListener("auth:logout", () => {
      setLoggedIn(false);
    });
  }, []);

  if (!loggedIn) {
    return <Login onLogin={() => setLoggedIn(true)} />;
  }

  return (
    <div>
      <div style={{ display: "flex", gap: 10, padding: 10 }}>
        <button onClick={() => setPage("chat")}>Chat</button>
        <button onClick={() => setPage("dashboard")}>Dashboard</button>
        <button onClick={() => setPage("grafana")}>Grafana</button>
        <button
          onClick={() => {
            localStorage.removeItem("token");
            setLoggedIn(false);
          }}
        >
          Logout
        </button>
      </div>

      {page === "chat" && <Home />}
      {page === "dashboard" && <Dashboard />}
      {page === "grafana" && <Grafana />}
    </div>
  );
}

export default App;














// import { useEffect, useState } from "react";
// import Login from "./components/login";
// import Home from "./pages/home";
// import { isValidToken } from "./api/api";

// function App() {
//   const [loggedIn, setLoggedIn] =
//     useState(
//       isValidToken(localStorage.getItem("token"))
//     );

//   useEffect(() => {
//     function handleLogout() {
//       setLoggedIn(false);
//     }

//     window.addEventListener("auth:logout", handleLogout);

//     return () => {
//       window.removeEventListener("auth:logout", handleLogout);
//     };
//   }, []);

//   return (
//     <>
//       {loggedIn ? (
//         <Home />
//       ) : (
//         <Login
//           onLogin={() =>
//             setLoggedIn(true)
//           }
//         />
//       )}
//     </>
//   );
// }

// export default App;
