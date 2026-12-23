import PageIntro from "../components/layout/PageIntro";
import HistoryCard from "../components/history/HistoryCard";
import { useSafety } from "../context/SafetyContext";

export default function History() {
  const { history } = useSafety();
  return (
    <>
      <PageIntro eyebrow="ACTIVITY LOG" title="Safety history" text="Review the most recent SOS activity in this prototype." />
      <div className="narrow">
        {history.length === 0
          ? <HistoryCard title="No SOS sessions in this demo yet." text="Demo activity appears here when an SOS session starts or ends." />
          : history.map((h) => <HistoryCard key={h.id} title={h.text} text={new Date(h.id).toLocaleString()} />)}
      </div>
    </>
  );
}
