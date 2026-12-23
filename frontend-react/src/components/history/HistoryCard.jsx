import Icon from "../ui/Icon";

export default function HistoryCard({ title, text }) {
  return <article className="card history"><Icon name="clock" size={22} /><h3>{title}</h3><p className="muted">{text}</p></article>;
}
