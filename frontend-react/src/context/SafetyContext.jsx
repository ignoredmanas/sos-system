import { createContext, useContext, useState } from "react";
import useStored from "../hooks/useStored";

const Ctx = createContext();
export const useSafety = () => useContext(Ctx);
const SAMPLE = [
  { name: "Anika Rao", relation: "Sister" },
  { name: "Meera Shah", relation: "Friend" },
];

export function SafetyProvider({ children }) {
  const [contacts, setContacts] = useStored("contacts", SAMPLE);
  const [history, setHistory] = useStored("history", []);
  const [sos, setSos] = useStored("sos", false);
  const [sharing, setSharing] = useState(false);
  const [dialog, setDialog] = useState(null); // { type, contact }

  const log = (text) => setHistory((h) => [{ id: Date.now(), text }, ...h]);
  const value = {
    contacts, history, sos, sharing, setSharing, dialog, setDialog,
    addContact: (c) => setContacts((list) => (list.length < 5 ? [...list, c] : list)),
    startSos: () => { setSos(true); log("SOS session started"); },
    stopSos: () => { setSos(false); log("SOS session ended"); },
  };
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>;
}
