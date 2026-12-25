import Modal from "../ui/Modal";
import TextField from "../ui/TextField";
import { useSafety } from "../../context/SafetyContext";

export default function AddContact({ close }) {
  const { addContact } = useSafety();
  const save = (data) => { addContact(Object.fromEntries(data)); close(); };
  return (
    <Modal eyebrow="TRUSTED CONTACTS" title="Add a contact" text="This prototype adds one sample contact." action="Add demo contact" onClose={close} onSubmit={save}>
      <TextField label="Name" name="name" placeholder="Leena Patel" required />
      <TextField label="Phone number" name="phone" type="tel" placeholder="+1 (202) 555-0142" required />
      <TextField label="Relation (optional)" name="relation" placeholder="Neighbor" />
    </Modal>
  );
}
