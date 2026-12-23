import { NavLink } from "react-router-dom";
import Brand from "./Brand";
import Icon from "../ui/Icon";
import { useAuth } from "../../context/AuthContext";
import { useTheme } from "../../context/ThemeContext";

const TABS = [["/", "grid", "Dashboard"], ["/contacts", "users", "Contacts"], ["/history", "clock", "History"]];

export default function TopBar() {
  const { signOut } = useAuth();
  const { dark, toggle } = useTheme();
  return (
    <header className="topbar">
      <div className="topbar-row">
        <Brand />
        <div className="actions">
          <button className="nav-btn" onClick={toggle} aria-label="Toggle theme"><Icon name={dark ? "sun" : "moon"} /><span>{dark ? "Light" : "Dark"} mode</span></button>
          <button className="nav-btn" onClick={signOut} aria-label="Sign out"><Icon name="exit" /><span>Sign out</span></button>
        </div>
      </div>
      <nav className="tabs">
        {TABS.map(([to, icon, label]) => <NavLink key={to} to={to} end className="nav-btn"><Icon name={icon} />{label}</NavLink>)}
      </nav>
    </header>
  );
}
