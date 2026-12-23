import { Navigate, Outlet } from "react-router-dom";
import Brand from "../components/layout/Brand";
import Icon from "../components/ui/Icon";
import { useAuth } from "../context/AuthContext";

export default function AuthLayout() {
  if (useAuth().user) return <Navigate to="/" />;
  return (
    <div className="auth">
      <aside className="brand-panel">
        <Brand />
        <div>
          <p className="eyebrow">PERSONAL SAFETY</p>
          <span className="big-shield"><Icon name="shield" size={44} /></span>
          <h2>Stay connected.<br />Stay in control.</h2>
          <p>Reach trusted people and decide when to share your location.</p>
        </div>
        <p className="eyebrow">SOS SAFE / INTERACTIVE DEMO</p>
      </aside>
      <main className="auth-column"><div className="phone-only"><Brand /></div><Outlet /></main>
    </div>
  );
}
