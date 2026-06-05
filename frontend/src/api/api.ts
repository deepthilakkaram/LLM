const API_URL = import.meta.env.VITE_API_URL;

function getApiUrl() {
  if (!API_URL) {
    throw new Error("VITE_API_URL is missing. Restart Vite after setting frontend/.env.");
  }

  return API_URL;
}

async function readJsonResponse(res: Response) {
  const data = await res.json().catch(() => ({}));

  if (!res.ok) {
    if (res.status === 401) {
      localStorage.removeItem("token");
      window.dispatchEvent(new Event("auth:logout"));
    }

    throw new Error(data.detail || `Request failed (${res.status})`);
  }

  return data;
}

function getAuthHeaders() {
  const token = localStorage.getItem("token");

  if (!isValidToken(token)) {
    localStorage.removeItem("token");
    window.dispatchEvent(new Event("auth:logout"));
    throw new Error("Please login again.");
  }

  return {
    Authorization: `Bearer ${token}`,
  };
}

export async function login(username: string, password: string) {
  const res = await fetch(`${getApiUrl()}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });

  return readJsonResponse(res);
}

export async function sendPrompt(prompt: string, tenant_id = 1) {
  const res = await fetch(`${getApiUrl()}/v1/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      ...getAuthHeaders(),
    },
    body: JSON.stringify({
      tenant_id,
      prompt,
    }),
  });

  return readJsonResponse(res);
}

export function isValidToken(token: string | null) {
  return !!token && token !== "undefined" && token.split(".").length === 3;
}

export async function getDashboardStats() {
  const res = await fetch(`${getApiUrl()}/dashboard/stats`, {
    headers: getAuthHeaders(),
  });

  return readJsonResponse(res);
}

export async function getLogs(limit = 50) {
  const res = await fetch(`${getApiUrl()}/dashboard/requests?limit=${limit}`, {
    headers: getAuthHeaders(),
  });

  return readJsonResponse(res);
}








// const API_URL = import.meta.env.VITE_API_URL;

// export function isValidToken(token: string | null) {
//   return !!token && token !== "undefined" && token.split(".").length === 3;
// }

// async function readJsonResponse(response: Response) {
//   const data = await response.json();

//   if (!response.ok) {
//     if (response.status === 401) {
//       localStorage.removeItem("token");
//       window.dispatchEvent(new Event("auth:logout"));
//     }

//     throw new Error(data.detail || "Request failed");
//   }

//   return data;
// }

// /* ---------------- LOGIN ---------------- */
// export async function login(username: string, password: string) {
//   const formData = new URLSearchParams();

//   formData.append("username", username);
//   formData.append("password", password);

//   const response = await fetch(`${API_URL}/auth/login`, {
//     method: "POST",
//     headers: {
//       "Content-Type": "application/x-www-form-urlencoded",
//     },
//     body: formData,
//   });

//   return readJsonResponse(response);
// }

// /* ---------------- CHAT ---------------- */
// export async function sendPrompt(prompt: string) {
//   const token = localStorage.getItem("token");

//   if (!isValidToken(token)) {
//     localStorage.removeItem("token");
//     window.dispatchEvent(new Event("auth:logout"));
//     throw new Error("No token found. Please login again.");
//   }

//   const response = await fetch(`${API_URL}/v1/chat`, {
//     method: "POST",
//     headers: {
//       "Content-Type": "application/json",
//       Authorization: `Bearer ${token}`,
//     },
//     body: JSON.stringify({
//       tenant_id: 1,
//       prompt,
//       preferred_provider: "groq",
//     }),
//   });

//   return readJsonResponse(response);
// }

