import { createContext, useContext, useEffect } from "react";
import useStored from "../hooks/useStored";

const Ctx = createContext();
export const useTheme = () => useContext(Ctx);

export function ThemeProvider({ children }) {
  const [dark, setDark] = useStored("dark", false);
  useEffect(() => { document.documentElement.dataset.theme = dark ? "dark" : "light"; }, [dark]);
  return <Ctx.Provider value={{ dark, toggle: () => setDark(!dark) }}>{children}</Ctx.Provider>;
}
