import { useEffect, useRef } from "react";

export default function Modal({ eyebrow, title, text, onClose, onSubmit, action, children }) {
  const ref = useRef(null);
  useEffect(() => { if (!ref.current.open) ref.current.showModal(); }, []);
  return (
    <dialog ref={ref} className="modal" onClose={onClose}>
      <form onSubmit={(e) => { e.preventDefault(); onSubmit(new FormData(e.target)); }}>
        <p className="eyebrow">{eyebrow}</p>
        <h2>{title}</h2>
        <p className="muted">{text}</p>
        {children}
        <div className="modal-actions">
          <button type="button" className="btn" onClick={onClose}>Cancel</button>
          <button className="btn primary">{action}</button>
        </div>
      </form>
    </dialog>
  );
}
