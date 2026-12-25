import Icon from "../ui/Icon";
import { useSafety } from "../../context/SafetyContext";

export default function SosCard() {
  const { sos, setDialog } = useSafety();
  return (
    <section className="card panel sos-card">
      <div className="panel-head">
        <h2><Icon name="shield" size={19} />Emergency SOS</h2>
        <span className={sos ? "badge alert" : "badge"}>{sos ? "SOS active" : "Standby"}</span>
      </div>
      <div className="sos-stage">
        <div className="ring"><div className="ring inner">
          <button className="sos-btn" disabled={sos} onClick={() => setDialog({ type: "start" })}>SOS<small>{sos ? "ACTIVE" : "ACTIVATE"}</small></button>
        </div></div>
        <p>{sos ? "This is an active demo. No alert was sent." : "Tap SOS to open the alert confirmation."}</p>
      </div>
      {sos
        ? <button className="btn" onClick={() => setDialog({ type: "stop" })}>Stop SOS</button>
        : <p className="hint"><Icon name="lock" size={15} />No real alerts are sent in this demo.</p>}
    </section>
  );
}
