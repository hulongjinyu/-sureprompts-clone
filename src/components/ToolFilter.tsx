"use client";

import Link from "next/link";
import { useMemo, useState } from "react";
import type { Tool } from "@/lib/data";
import { CATEGORIES } from "@/lib/site";

export default function ToolFilter({ tools }: { tools: Tool[] }) {
  const [q, setQ] = useState("");
  const [cat, setCat] = useState<string>("all");

  const filtered = useMemo(() => {
    const kw = q.trim().toLowerCase();
    return tools.filter((t) => {
      if (cat !== "all" && t.category !== cat) return false;
      if (!kw) return true;
      return (
        t.name.toLowerCase().includes(kw) ||
        t.vendor.toLowerCase().includes(kw) ||
        t.description_en.toLowerCase().includes(kw) ||
        t.best_for.some((b) => b.toLowerCase().includes(kw))
      );
    });
  }, [q, cat, tools]);

  return (
    <div>
      <div className="flex flex-col sm:flex-row gap-3 mb-6">
        <input
          value={q}
          onChange={(e) => setQ(e.target.value)}
          placeholder="Search tools by name, vendor or use-case..."
          className="flex-1 rounded-md border border-gray-300 px-4 py-2 focus:outline-none focus:ring-2 focus:ring-brand-500"
        />
        <select
          value={cat}
          onChange={(e) => setCat(e.target.value)}
          className="rounded-md border border-gray-300 px-3 py-2"
        >
          <option value="all">All categories</option>
          {Object.values(CATEGORIES).map((c) => (
            <option key={c.slug} value={c.slug}>
              {c.label_en}
            </option>
          ))}
        </select>
      </div>

      <div className="text-sm text-gray-500 mb-4">{filtered.length} tools</div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {filtered.map((t) => (
          <Link
            key={t.slug}
            href={`/tools/${t.category}/${t.slug}/`}
            className="rounded-xl border border-gray-200 p-4 hover:shadow-md hover:border-brand-500 transition bg-white"
          >
            <div className="flex items-center justify-between mb-2">
              <div className="font-semibold text-gray-900">{t.name}</div>
              <div className="text-xs text-gray-500">{t.vendor}</div>
            </div>
            <p className="text-sm text-gray-600 line-clamp-3 min-h-[3.5em]">
              {t.description_en}
            </p>
            <div className="mt-3 flex items-center justify-between text-xs">
              <span className="uppercase tracking-wide text-brand-600">
                {t.category}
              </span>
              <span className="text-gray-500">
                {t.free_tier
                  ? "Free tier · "
                  : t.starting_price_usd > 0
                  ? "From "
                  : ""}
                {t.starting_price_usd > 0 && `$${t.starting_price_usd}/mo`}
              </span>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}
