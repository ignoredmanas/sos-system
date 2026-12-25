import Icon from "../ui/Icon";
import { useTheme } from "../../context/ThemeContext";

export default function StreetMap({ sharing, moved }) {
  const { dark } = useTheme();
  return (
    <div className="map" role="img" aria-label="Sample map">
      <img className="map-bg" src={`/assets/${dark ? "map-dark" : "map"}.svg`} alt="" />
      {sharing && <img className="trail" src="/assets/trail.svg" alt="" />}
      <span className={moved ? "marker moved" : "marker"}><Icon name="pin" size={17} /></span>
      <span className="map-label">SAMPLE MAP</span>
      <span className="park-label">RIVER PARK</span>
    </div>
  );
}
