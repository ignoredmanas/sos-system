import ContactItem from "./ContactItem";
import { useSafety } from "../../context/SafetyContext";

export default function ContactList({ compact }) {
  const { contacts } = useSafety();
  return <ul className={compact ? "contacts compact" : "contacts"}>{contacts.map((c, i) => <ContactItem key={i} contact={c} />)}</ul>;
}
