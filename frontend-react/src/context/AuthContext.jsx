import { createContext, useContext } from "react";
import useStored from "../hooks/useStored";

const Ctx = createContext();
export const useAuth = () => useContext(Ctx);

export function AuthProvider({ children }) {
  const [user, setUser] = useStored("user", null);
  return <Ctx.Provider value={{ user, signIn: (email) => setUser({ email }), signOut: () => setUser(null) }}>{children}</Ctx.Provider>;
}
