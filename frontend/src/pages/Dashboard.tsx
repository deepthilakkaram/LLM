import { useEffect, useState } from "react";
import { getDashboardStats, getLogs } from "../api/api";
import StatsCard from "../components/StatsCard";

function Dashboard() {
  const [stats, setStats] = useState<any>(null);
  const [logs, setLogs] = useState<any[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    async function load() {
      try {
        const s = await getDashboardStats();
        const l = await getLogs();

        setStats(s);
        setLogs(l);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Request failed");
      }
    }

    load();
  }, []);

  return (
    <div style={styles.container}>
      <h1>📊 Admin Dashboard</h1>

      {error && <p style={styles.error}>{error}</p>}

      {stats && (
        <div style={styles.statsRow}>
          <StatsCard title="Requests" value={stats.total_requests} />
          <StatsCard title="Cost ($)" value={stats.total_cost_usd} />
          <StatsCard title="Tenants" value={stats.active_tenants} />
        </div>
      )}

      <h2>📡 Live Logs</h2>

      <table style={styles.table}>
        <thead>
          <tr>
            <th>Tenant</th>
            <th>Provider</th>
            <th>Model</th>
            <th>Tokens</th>
            <th>Cost</th>
            <th>Latency</th>
          </tr>
        </thead>

        <tbody>
          {logs.map((log, i) => (
            <tr key={i}>
              <td>{log.tenant_id}</td>
              <td>{log.provider}</td>
              <td>{log.model}</td>
              <td>{log.prompt_tokens + log.completion_tokens}</td>
              <td>{log.cost_usd}</td>
              <td>{log.latency_ms}ms</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

const styles: any = {
  container: {
    padding: "20px",
  },
  statsRow: {
    display: "flex",
    gap: "15px",
    marginBottom: "20px",
  },
  table: {
    width: "100%",
    marginTop: "10px",
    borderCollapse: "collapse",
  },
  error: {
    color: "#b91c1c",
    fontWeight: 600,
  },
};

export default Dashboard;
