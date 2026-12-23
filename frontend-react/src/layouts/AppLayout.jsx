import { Navigate, Outlet } from "react-router-dom";
import TopBar from "../components/layout/TopBar";
import Dialogs from "../components/dialogs/Dialogs";
import { useAuth } from "../context/AuthContext";

export default function AppLayout() {
  if (!useAuth().user) return <Navigate to="/login" />;
  return (
    <>
      <TopBar />
      <main className="page"><Outlet /></main>
      <footer className="footer"><b>SOS SAFE / PROTOTYPE</b><span>Simulated alerts, calls and location data</span></footer>
      <Dialogs />
    </>
  );
}
