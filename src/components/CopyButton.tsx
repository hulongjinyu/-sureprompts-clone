"use client";

import { useState } from "react";

export default function CopyButton({ text, label = "Copy prompt" }: { text: string; label?: string }) {
  const [ok, setOk] = useState(false);

  async function onCopy() {
    try {
      await navigator.clipboard.writeText(text);
      setOk(true);
      setTimeout(() => setOk(false), 1600);
    } catch {
      // Fallback for insecure origins etc.
      const ta = document.createElement("textarea");
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      document.body.removeChild(ta);
      setOk(true);
      setTimeout(() => setOk(false), 1600);
    }
  }

  return (
    <button
      onClick={onCopy}
      className="inline-flex items-center gap-2 rounded-md bg-brand-600 hover:bg-brand-700 text-white px-4 py-2 text-sm font-medium transition"
    >
      {ok ? "✓ Copied" : label}
    </button>
  );
}
