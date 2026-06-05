import { useEffect, useMemo, useState } from "react";
import type { CSSProperties } from "react";
import { getLogs } from "../api/api";

type RequestLog = {
  id: number;
  tenant_id: number;
  provider: string;
  model: string;
  prompt_tokens: number;
  completion_tokens: number;
  cost_usd: number;
  latency_ms: number;
  created_at: string;
};

type Point = {
  label: string;
  value: number;
};

function formatCost(value: number) {
  return `$${value.toFixed(6)}`;
}

function formatNumber(value: number) {
  return new Intl.NumberFormat().format(Math.round(value));
}

function groupSum<T extends string | number>(
  logs: RequestLog[],
  keyFn: (log: RequestLog) => T,
  valueFn: (log: RequestLog) => number
) {
  return logs.reduce<Record<string, number>>((acc, log) => {
    const key = String(keyFn(log));
    acc[key] = (acc[key] || 0) + valueFn(log);
    return acc;
  }, {});
}

function toPoints(grouped: Record<string, number>) {
  return Object.entries(grouped)
    .map(([label, value]) => ({ label, value }))
    .sort((a, b) => b.value - a.value);
}

function getTimeLabel(createdAt: string) {
  const date = new Date(createdAt);

  if (Number.isNaN(date.getTime())) {
    return createdAt.slice(0, 16);
  }

  return date.toLocaleTimeString([], {
    hour: "2-digit",
    minute: "2-digit",
  });
}

function StatCard({
  title,
  value,
  helper,
}: {
  title: string;
  value: string;
  helper: string;
}) {
  return (
    <section style={styles.statCard}>
      <p style={styles.statTitle}>{title}</p>
      <strong style={styles.statValue}>{value}</strong>
      <span style={styles.statHelper}>{helper}</span>
    </section>
  );
}

function BarChart({
  title,
  points,
  valueFormatter = formatNumber,
}: {
  title: string;
  points: Point[];
  valueFormatter?: (value: number) => string;
}) {
  const max = Math.max(...points.map((point) => point.value), 1);

  return (
    <section style={styles.chartPanel}>
      <h2 style={styles.panelTitle}>{title}</h2>
      <div style={styles.barList}>
        {points.length === 0 && <p style={styles.emptyText}>No data yet</p>}
        {points.map((point) => (
          <div key={point.label} style={styles.barRow}>
            <span style={styles.barLabel}>{point.label}</span>
            <div style={styles.barTrack}>
              <div
                style={{
                  ...styles.barFill,
                  width: `${Math.max((point.value / max) * 100, 4)}%`,
                }}
              />
            </div>
            <span style={styles.barValue}>{valueFormatter(point.value)}</span>
          </div>
        ))}
      </div>
    </section>
  );
}

function LineChart({
  title,
  points,
  unit,
}: {
  title: string;
  points: Point[];
  unit: string;
}) {
  const width = 640;
  const height = 220;
  const padding = 28;
  const max = Math.max(...points.map((point) => point.value), 1);
  const usableWidth = width - padding * 2;
  const usableHeight = height - padding * 2;
  const coordinates = points.map((point, index) => {
    const x =
      points.length === 1
        ? width / 2
        : padding + (index / (points.length - 1)) * usableWidth;
    const y = height - padding - (point.value / max) * usableHeight;
    return { ...point, x, y };
  });
  const path = coordinates
    .map((point, index) => `${index === 0 ? "M" : "L"} ${point.x} ${point.y}`)
    .join(" ");

  return (
    <section style={styles.chartPanel}>
      <h2 style={styles.panelTitle}>{title}</h2>
      {points.length === 0 ? (
        <p style={styles.emptyText}>No data yet</p>
      ) : (
        <svg viewBox={`0 0 ${width} ${height}`} style={styles.svgChart}>
          <line
            x1={padding}
            x2={width - padding}
            y1={height - padding}
            y2={height - padding}
            stroke="#d1d5db"
          />
          <line
            x1={padding}
            x2={padding}
            y1={padding}
            y2={height - padding}
            stroke="#d1d5db"
          />
          <path d={path} fill="none" stroke="#2563eb" strokeWidth="4" />
          {coordinates.map((point) => (
            <g key={`${point.label}-${point.x}`}>
              <circle cx={point.x} cy={point.y} r="5" fill="#111827" />
              <title>{`${point.label}: ${point.value.toFixed(2)} ${unit}`}</title>
            </g>
          ))}
          <text x={padding} y={20} fill="#4b5563" fontSize="13">
            {`${max.toFixed(2)} ${unit}`}
          </text>
          <text x={padding} y={height - 6} fill="#4b5563" fontSize="13">
            {points[0]?.label}
          </text>
          <text
            x={width - padding}
            y={height - 6}
            fill="#4b5563"
            fontSize="13"
            textAnchor="end"
          >
            {points[points.length - 1]?.label}
          </text>
        </svg>
      )}
    </section>
  );
}

function Grafana() {
  const [logs, setLogs] = useState<RequestLog[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  async function loadLogs() {
    try {
      setError("");
      const data = await getLogs(200);
      setLogs(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to fetch");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadLogs();
    const timer = window.setInterval(loadLogs, 10000);
    return () => window.clearInterval(timer);
  }, []);

  const dashboard = useMemo(() => {
    const sortedLogs = [...logs].sort(
      (a, b) =>
        new Date(a.created_at).getTime() - new Date(b.created_at).getTime()
    );
    const totalRequests = logs.length;
    const totalCost = logs.reduce((sum, log) => sum + Number(log.cost_usd), 0);
    const totalTokens = logs.reduce(
      (sum, log) => sum + log.prompt_tokens + log.completion_tokens,
      0
    );
    const averageLatency =
      logs.reduce((sum, log) => sum + Number(log.latency_ms), 0) /
      Math.max(logs.length, 1);

    return {
      averageLatency,
      costByTenant: toPoints(
        groupSum(logs, (log) => log.tenant_id, (log) => Number(log.cost_usd))
      ),
      latencyPoints: sortedLogs.slice(-24).map((log) => ({
        label: getTimeLabel(log.created_at),
        value: Number(log.latency_ms),
      })),
      providerUsage: toPoints(
        groupSum(logs, (log) => log.provider || "unknown", () => 1)
      ),
      requestPoints: sortedLogs.slice(-24).map((log, index) => ({
        label: getTimeLabel(log.created_at),
        value: index + 1,
      })),
      totalCost,
      totalRequests,
      totalTokens,
    };
  }, [logs]);

  return (
    <main style={styles.container}>
      <section style={styles.header}>
        <div>
          <p style={styles.eyebrow}>Observability</p>
          <h1 style={styles.title}>LLM Gateway Metrics</h1>
        </div>

        <button type="button" style={styles.refreshBtn} onClick={loadLogs}>
          {loading ? "Loading..." : "Refresh"}
        </button>
      </section>

      {error && <p style={styles.error}>{error}</p>}

      <section style={styles.statsGrid}>
        <StatCard
          title="Total Requests"
          value={formatNumber(dashboard.totalRequests)}
          helper="Recent request logs"
        />
        <StatCard
          title="Total Cost"
          value={formatCost(dashboard.totalCost)}
          helper="Across all tenants"
        />
        <StatCard
          title="Total Tokens"
          value={formatNumber(dashboard.totalTokens)}
          helper="Prompt + completion"
        />
        <StatCard
          title="Avg Latency"
          value={`${dashboard.averageLatency.toFixed(0)} ms`}
          helper="Recent average"
        />
      </section>

      <section style={styles.chartGrid}>
        <LineChart
          title="Total Requests"
          points={dashboard.requestPoints}
          unit="requests"
        />
        <LineChart
          title="Latency"
          points={dashboard.latencyPoints}
          unit="ms"
        />
        <BarChart
          title="Provider Usage"
          points={dashboard.providerUsage}
        />
        <BarChart
          title="Cost Per Tenant"
          points={dashboard.costByTenant}
          valueFormatter={formatCost}
        />
      </section>

      <section style={styles.tablePanel}>
        <h2 style={styles.panelTitle}>Recent Requests</h2>
        <table style={styles.table}>
          <thead>
            <tr>
              <th style={styles.th}>Tenant</th>
              <th style={styles.th}>Provider</th>
              <th style={styles.th}>Tokens</th>
              <th style={styles.th}>Cost</th>
              <th style={styles.th}>Latency</th>
              <th style={styles.th}>Time</th>
            </tr>
          </thead>
          <tbody>
            {logs.slice(0, 12).map((log) => (
              <tr key={log.id}>
                <td style={styles.td}>{log.tenant_id}</td>
                <td style={styles.td}>{log.provider}</td>
                <td style={styles.td}>
                  {formatNumber(log.prompt_tokens + log.completion_tokens)}
                </td>
                <td style={styles.td}>{formatCost(Number(log.cost_usd))}</td>
                <td style={styles.td}>{log.latency_ms} ms</td>
                <td style={styles.td}>{getTimeLabel(log.created_at)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </main>
  );
}

const styles: Record<string, CSSProperties> = {
  container: {
    background: "#f8fafc",
    boxSizing: "border-box",
    minHeight: "calc(100vh - 62px)",
    padding: "20px",
    textAlign: "left",
  },
  header: {
    alignItems: "center",
    display: "flex",
    gap: "16px",
    justifyContent: "space-between",
    marginBottom: "18px",
  },
  eyebrow: {
    color: "#2563eb",
    fontSize: "13px",
    fontWeight: 700,
    letterSpacing: "0",
    margin: 0,
    textTransform: "uppercase",
  },
  title: {
    color: "#111827",
    fontSize: "30px",
    fontWeight: 700,
    letterSpacing: "0",
    margin: "4px 0 0",
  },
  refreshBtn: {
    background: "#111827",
    border: "none",
    borderRadius: "6px",
    color: "white",
    cursor: "pointer",
    fontWeight: 700,
    padding: "10px 14px",
  },
  error: {
    background: "#fee2e2",
    border: "1px solid #fecaca",
    borderRadius: "8px",
    color: "#991b1b",
    fontWeight: 700,
    margin: "0 0 16px",
    padding: "12px",
  },
  statsGrid: {
    display: "grid",
    gap: "14px",
    gridTemplateColumns: "repeat(auto-fit, minmax(180px, 1fr))",
    marginBottom: "14px",
  },
  statCard: {
    background: "white",
    border: "1px solid #e5e7eb",
    borderRadius: "8px",
    boxShadow: "0 1px 2px rgba(15, 23, 42, 0.06)",
    padding: "16px",
  },
  statTitle: {
    color: "#64748b",
    fontSize: "13px",
    fontWeight: 700,
    margin: "0 0 8px",
    textTransform: "uppercase",
  },
  statValue: {
    color: "#0f172a",
    display: "block",
    fontSize: "26px",
    lineHeight: 1.1,
  },
  statHelper: {
    color: "#64748b",
    display: "block",
    fontSize: "13px",
    marginTop: "8px",
  },
  chartGrid: {
    display: "grid",
    gap: "14px",
    gridTemplateColumns: "repeat(auto-fit, minmax(320px, 1fr))",
  },
  chartPanel: {
    background: "white",
    border: "1px solid #e5e7eb",
    borderRadius: "8px",
    boxShadow: "0 1px 2px rgba(15, 23, 42, 0.06)",
    minHeight: "292px",
    padding: "16px",
  },
  panelTitle: {
    color: "#111827",
    fontSize: "18px",
    fontWeight: 700,
    letterSpacing: "0",
    margin: "0 0 14px",
  },
  svgChart: {
    display: "block",
    height: "240px",
    width: "100%",
  },
  barList: {
    display: "flex",
    flexDirection: "column",
    gap: "14px",
  },
  barRow: {
    alignItems: "center",
    display: "grid",
    gap: "10px",
    gridTemplateColumns: "90px 1fr 96px",
  },
  barLabel: {
    color: "#334155",
    fontSize: "14px",
    fontWeight: 700,
    overflow: "hidden",
    textOverflow: "ellipsis",
    whiteSpace: "nowrap",
  },
  barTrack: {
    background: "#e5e7eb",
    borderRadius: "999px",
    height: "12px",
    overflow: "hidden",
  },
  barFill: {
    background: "#2563eb",
    borderRadius: "999px",
    height: "100%",
  },
  barValue: {
    color: "#475569",
    fontSize: "13px",
    fontVariantNumeric: "tabular-nums",
    textAlign: "right",
  },
  emptyText: {
    color: "#64748b",
    margin: 0,
  },
  tablePanel: {
    background: "white",
    border: "1px solid #e5e7eb",
    borderRadius: "8px",
    boxShadow: "0 1px 2px rgba(15, 23, 42, 0.06)",
    marginTop: "14px",
    overflowX: "auto",
    padding: "16px",
  },
  table: {
    borderCollapse: "collapse",
    minWidth: "720px",
    width: "100%",
  },
  th: {
    borderBottom: "1px solid #e5e7eb",
    color: "#64748b",
    fontSize: "13px",
    padding: "10px",
    textAlign: "left",
    textTransform: "uppercase",
  },
  td: {
    borderBottom: "1px solid #f1f5f9",
    color: "#334155",
    fontSize: "14px",
    padding: "10px",
  },
};

export default Grafana;
