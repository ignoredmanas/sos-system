import Modal from "../ui/Modal";
import { useSafety } from "../../context/SafetyContext";

export default function StopSos({ close }) {
  const { stopSos } = useSafety();
  return <Modal eyebrow="EMERGENCY SOS" title="Stop SOS?" action="Stop SOS" onClose={close} onSubmit={() => { stopSos(); close(); }}
    text="This ends your demo SOS session. If you are sharing location, it will stay on until you stop it separately." />;
}
