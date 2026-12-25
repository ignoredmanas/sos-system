import { createRoot } from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import App from "./App";
import { AuthProvider } from "./context/AuthContext";
import { ThemeProvider } from "./context/ThemeContext";
import { SafetyProvider } from "./context/SafetyContext";
import "./styles/tokens.css";
import "./styles/base.css";
import "./styles/layout.css";
import "./styles/dashboard.css";

createRoot(document.getElementById("root")).render(
  <BrowserRouter><ThemeProvider><AuthProvider><SafetyProvider><App /></SafetyProvider></AuthProvider></ThemeProvider></BrowserRouter>
);
