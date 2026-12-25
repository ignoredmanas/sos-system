export default function TextField({ label, ...props }) {
  return <label className="field">{label}<input {...props} /></label>;
}
