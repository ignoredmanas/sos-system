import PageIntro from "../components/layout/PageIntro";
import ContactList from "../components/contacts/ContactList";
import AddButton from "../components/contacts/AddButton";
import { useSafety } from "../context/SafetyContext";

export default function Contacts() {
  const { contacts } = useSafety();
  return (
    <>
      <PageIntro eyebrow="YOUR SAFETY CIRCLE" title="Trusted contacts" text="Keep the people you trust one tap away." />
      <div className="narrow">
        <div className="section-head"><span className="muted">{contacts.length} of 5</span><AddButton /></div>
        <ContactList />
      </div>
    </>
  );
}
