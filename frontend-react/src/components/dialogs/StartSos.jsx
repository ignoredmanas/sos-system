import Modal from "../ui/Modal";
import { useSafety } from "../../context/SafetyContext";

export default function StartSos({ close }) {
  const { startSos } = useSafety();
  return <Modal eyebrow="EMERGENCY SOS" title="Start SOS?" action="Start demo SOS" onClose={close} onSubmit={() => { startSos(); close(); }}
    text="This simulates an SOS alert. It does not call emergency services or notify your contacts. Location sharing is controlled separately." />;
}
