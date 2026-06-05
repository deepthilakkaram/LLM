import { useState } from "react";
import { login } from "../api/api";

type Props = {
  onLogin: () => void;
};

function Login({ onLogin }: Props) {
  const [username, setUsername] = useState("admin");
  const [password, setPassword] = useState("admin123");

  async function handleLogin() {
    try {
      const data = await login(username.trim(), password.trim());
      console.log("LOGIN RESPONSE =", data);

      localStorage.setItem("token", data.access_token);

      if (!data.access_token) {
        throw new Error("Login response did not include a token");
      }

      localStorage.setItem("token", data.access_token);
      onLogin();
    } catch (error) {
      console.error(error);
      alert(error instanceof Error ? error.message : "Login failed");
    }
  }

  return (
    <div>
      <h2>Login</h2>

      <input
        value={username}
        onChange={(e) => setUsername(e.target.value)}
      />

      <br />
      <br />

      <input
        type="password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
      />

      <br />
      <br />

      <button onClick={handleLogin}>Login</button>
    </div>
  );
}

export default Login;





















// import { useState } from "react";
// import { login } from "../api/api";

// type Props = {
//   onLogin: () => void;
// };

// function Login({ onLogin }: Props) {
//   const [username, setUsername] =
//     useState("admin");

//   const [password, setPassword] =
//     useState("admin");

//   async function handleLogin() {
//     try {
//       if (!data.access_token) {
//           throw new Error("Login response did not include a token");
// }
//       localStorage.setItem("token", data.access_token);
//       const data = await login(
//         username,
//         password
//       );

//       if (!data.access_token) {
//         throw new Error("Login response did not include a token");
//       }

//       localStorage.setItem(
//         "token",
//         data.access_token
//       );

//       onLogin();
//     } catch {
//       alert("Login failed");
//     }
//   }

//   return (
//     <div>
//       <h2>Login</h2>

//       <input
//         value={username}
//         onChange={(e) =>
//           setUsername(e.target.value)
//         }
//       />

//       <br />
//       <br />

//       <input
//         type="password"
//         value={password}
//         onChange={(e) =>
//           setPassword(e.target.value)
//         }
//       />

//       <br />
//       <br />

//       <button onClick={handleLogin}>
//         Login
//       </button>
//     </div>
//   );
// }

// export default Login;
