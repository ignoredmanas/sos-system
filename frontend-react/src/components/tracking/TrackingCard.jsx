import { useState } from "react";
import Icon from "../ui/Icon";
import StreetMap from "./StreetMap";
import { useSafety } from "../../context/SafetyContext";

export default function TrackingCard() {
  const { sharing, setSharing } = useSafety();
  const [moved, setMoved] = useState(false);
  return (
    <section className="card panel tracking-card">
      <div className="panel-head">
        <h2><Icon name="pin" size={19} />Live tracking</h2>
        <span className={sharing ? "badge safe" : "badge"}>{sharing ? "Sharing on" : "Private"}</span>
      </div>
      <StreetMap sharing={sharing} moved={sharing && moved} />
      <div className="map-controls">
        <div><b>{sharing ? "Demo location sharing" : "Location is private"}</b><small>Illustrative map · no GPS access</small></div>
        <div className="actions">
          <button className="btn" onClick={() => { setSharing(!sharing); setMoved(false); }}>{sharing ? "Stop sharing" : "Share location"}</button>
          {sharing && <button className="btn" aria-label="Refresh location" onClick={() => setMoved(!moved)}>↻</button>}
        </div>
      </div>
    </section>
  );
}
