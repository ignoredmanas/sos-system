export default function Icon({ name, size = 16 }) {
  const url = `url(/assets/${name}.svg)`;
  return <span className="icon" aria-hidden="true" style={{ width: size, height: size, maskImage: url, WebkitMaskImage: url }} />;
}
