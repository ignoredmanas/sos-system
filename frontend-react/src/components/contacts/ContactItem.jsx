import Icon from "../ui/Icon";
import { useSafety } from "../../context/SafetyContext";

export default function ContactItem({ contact }) {
  const { setDialog } = useSafety();
  return (
    <li className="card contact">
      <span className="tile"><Icon name="users" size={18} /></span>
      <div><b>{contact.name}</b><small>{[contact.relation, "Sample contact"].filter(Boolean).join(" · ")}</small></div>
      <button className="btn" onClick={() => setDialog({ type: "call", contact })}><Icon name="phone" />Call</button>
    </li>
  );
}
