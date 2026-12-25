import { Link } from "react-router-dom";
import TextField from "../components/ui/TextField";
import Icon from "../components/ui/Icon";
import { useAuth } from "../context/AuthContext";

export default function AuthForm({ signup }) {
  const { signIn } = useAuth();
  const submit = (e) => { e.preventDefault(); signIn(new FormData(e.target).get("email")); };
  return (
    <>
      <p className="eyebrow">YOUR SAFETY SPACE</p>
      <h1>{signup ? "Create account" : "Sign in"}</h1>
      <p className="muted">{signup ? "Set up a sample account to try SOS Safe." : "Open your safety dashboard with a demo account."}</p>
      <form className="card auth-form" onSubmit={submit}>
        {signup && <TextField label="Full name" name="name" placeholder="Aditi Rao" required />}
        <TextField label="Email address" name="email" type="email" placeholder="aditi@example.com" required />
        <TextField label="Password" name="password" type="password" placeholder="••••••••••" required />
        <button className="btn primary"><Icon name="arrow" />{signup ? "Create demo account" : "Sign in to demo"}</button>
        <small>Sample fields only. No account is created.</small>
      </form>
      <Link className="switch" to={signup ? "/login" : "/register"}>{signup ? "Already have an account? Sign in" : "New to SOS Safe? Create account"}</Link>
    </>
  );
}
