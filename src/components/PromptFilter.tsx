"use client";

import Link from "next/link";
import { useMemo, useState } from "react";
import type { Prompt } from "@/lib/data";
import { CATEGORIES } from "@/lib/site";

interface Props {
  prompts: Prompt[];
}

export default function PromptFilter({ prompts }: Props) {
  const [q, setQ] = useState("");
  const [cat, setCat] = useState<string>("all");

  const filtered = useMemo(() => {
    const kw = q.trim().toLowerCase();
    return prompts.filter((p) => {
      if (cat !== "all" && p.category !== cat) return false;
      if (!kw) return true;
      return (
        p.title_en.toLowerCase().includes(kw) ||
        p.title_zh.toLowerCase().includes(kw) ||
        p.tags.some((t) => t.toLowerCase().includes(kw)) ||
        p.sub_category.toLowerCase().includes(kw)
      );
    });
  }, [q, cat, prompts]);

  return (
    <div>
      <div className="flex flex-col sm:flex-row gap-3 mb-6">
        <input
          value={q}
          onChange={(e) => setQ(e.target.value)}
          placeholder="Search prompts, tags, sub-categories..."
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

      <div className="text-sm text-gray-500 mb-4">
        {filtered.length} prompts
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {filtered.map((p) => (
          <Link
            key={p.slug}
            href={`/prompts/${p.category}/${p.slug}/`}
            className="rounded-xl border border-gray-200 p-4 hover:shadow-md hover:border-brand-500 transition bg-white"
          >
            <div className="text-xs uppercase tracking-wide text-brand-600 mb-1">
              {p.category} · {p.sub_category.replace(/-/g, " ")}
            </div>
            <div className="font-semibold text-gray-900 mb-2 line-clamp-2">
              {p.title_en}
            </div>
            <p className="text-sm text-gray-600 line-clamp-3">
              {p.prompt_en.slice(0, 140)}…
            </p>
            <div className="mt-3 flex flex-wrap gap-1">
              {p.tags.slice(0, 3).map((t) => (
                <span
                  key={t}
                  className="text-xs bg-gray-100 text-gray-600 px-2 py-0.5 rounded"
                >
                  #{t}
                </span>
              ))}
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}
