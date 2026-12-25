import { useState } from "react";
import Modal from "../ui/Modal";
import Icon from "../ui/Icon";

export default function CallContact({ contact, close }) {
  const [done, setDone] = useState(false);
  return (
    <Modal eyebrow="QUICK CALL" title="Call trusted contact" text="No call will be placed in this demo."
      action={done ? "Simulated call complete" : "Simulate call"} onClose={close} onSubmit={() => (done ? close() : setDone(true))}>
      <p className="selected"><Icon name="phone" size={18} />{contact.name}</p>
    </Modal>
  );
}
