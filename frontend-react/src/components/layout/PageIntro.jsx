export default function PageIntro({ eyebrow, title, text, short }) {
  return (
    <section className="intro">
      <p className="eyebrow">{eyebrow}</p>
      <h1>{title}</h1>
      <p className="muted"><span className={short ? "wide-only" : ""}>{text}</span>{short && <span className="phone-only">{short}</span>}</p>
    </section>
  );
}
