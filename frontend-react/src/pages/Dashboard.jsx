import PageIntro from "../components/layout/PageIntro";
import TrackingCard from "../components/tracking/TrackingCard";
import SosCard from "../components/sos/SosCard";
import ContactList from "../components/contacts/ContactList";
import AddButton from "../components/contacts/AddButton";

export default function Dashboard() {
  return (
    <>
      <PageIntro eyebrow="PERSONAL SAFETY" title="Safety dashboard" text="Quick access to SOS, location sharing and the people you trust." short="SOS, location and your trusted contacts." />
      <div className="overview"><TrackingCard /><SosCard /></div>
      <div className="section-head dash"><h3>Trusted contacts</h3><AddButton /></div>
      <ContactList compact />
    </>
  );
}
