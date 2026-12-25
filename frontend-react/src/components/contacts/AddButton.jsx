import Icon from "../ui/Icon";
import { useSafety } from "../../context/SafetyContext";

export default function AddButton() {
  const { contacts, setDialog } = useSafety();
  return (
    <button className="btn soft" disabled={contacts.length >= 5} onClick={() => setDialog({ type: "add" })} aria-label="Add contact">
      <Icon name="plus" /><span>Add contact</span>
    </button>
  );
}
