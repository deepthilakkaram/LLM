type Props = {
  title: string;
  value: string | number;
  color?: string;
};

function StatsCard({ title, value, color }: Props) {
  return (
    <div style={{ ...styles.card, borderLeft: `5px solid ${color || "#3b82f6"}` }}>
      <h4>{title}</h4>
      <h2>{value}</h2>
    </div>
  );
}

const styles: any = {
  card: {
    flex: 1,
    background: "#1f2937",
    color: "white",
    padding: "15px",
    borderRadius: "10px",
    minWidth: "180px",
  },
};

export default StatsCard;