import Chat from "../components/chat";
import Sidebar from "../components/sidebar";
import { useState } from "react";

function Home() {
  const [page, setPage] = useState("chat");

  return (
    <div style={{ display: "flex" }}>
      <Sidebar page={page} setPage={setPage} />

      <div style={{ flex: 1 }}>
        {page === "chat" && <Chat />}
        {page === "dashboard" && <div>Open Dashboard Page</div>}
      </div>
    </div>
  );
}

export default Home;












// import Chat from "../components/chat";

// function Home() {
//   return (
//     <div>
//       <h1>LLM Gateway</h1>

//       <Chat />
//     </div>
//   );
// }

// export default Home;
