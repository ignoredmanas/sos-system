import { useSafety } from "../../context/SafetyContext";
import AddContact from "./AddContact";
import CallContact from "./CallContact";
import StartSos from "./StartSos";
import StopSos from "./StopSos";

const DIALOGS = { add: AddContact, call: CallContact, start: StartSos, stop: StopSos };

export default function Dialogs() {
  const { dialog, setDialog } = useSafety();
  if (!dialog) return null;
  const Dialog = DIALOGS[dialog.type];
  return <Dialog contact={dialog.contact} close={() => setDialog(null)} />;
}
