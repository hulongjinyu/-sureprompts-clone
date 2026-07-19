import { notFound } from "next/navigation";
import Link from "next/link";
import type { Metadata } from "next";
import {
  getAllTools,
  getPromptsForTool,
  getToolBySlug,
} from "@/lib/data";
import { CATEGORIES } from "@/lib/site";
import {
  breadcrumbSchema,
  faqSchema,
  jsonLd,
  toolSoftwareSchema,
} from "@/lib/seo";

interface Params {
  category: string;
  slug: string;
}

export function generateStaticParams() {
  return getAllTools().map((t) => ({ category: t.category, slug: t.slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<Params>;
}): Promise<Metadata> {
  const { category, slug } = await params;
  const t = getToolBySlug(category, slug);
  if (!t) return { title: "Tool not found" };
  return {
    title: `${t.name} Review, Pricing & Prompts`,
    description: t.description_en.slice(0, 155),
    alternates: {
      canonical: `/tools/${t.category}/${t.slug}/`,
    },
  };
}

export default async function ToolDetail({
  params,
}: {
  params: Promise<Params>;
}) {
  const { category, slug } = await params;
  const t = getToolBySlug(category, slug);
  if (!t) notFound();
  const cat = CATEGORIES[t.category];
  const relatedPrompts = getPromptsForTool(t, 6);

  const faqs = [
    {
      question: `What is ${t.name}?`,
      answer: t.description_en,
    },
    {
      question: `How much does ${t.name} cost?`,
      answer: t.free_tier
        ? `${t.name} offers a free tier. Paid plans start from around $${t.starting_price_usd}/month.`
        : `${t.name} paid plans start from around $${t.starting_price_usd}/month.`,
    },
    {
      question: `Is there a free trial for ${t.name}?`,
      answer: t.free_tier
        ? `Yes — ${t.name} offers a free tier so you can test it before committing.`
        : `${t.name} does not currently offer a free tier. See official pricing for the cheapest plan.`,
    },
    {
      question: `What is ${t.name} best for?`,
      answer: `${t.name} is best for: ${t.best_for.join(", ")}.`,
    },
  ];

  const bc = breadcrumbSchema([
    { name: "Home", path: "/" },
    { name: "Tools", path: "/tools/" },
    { name: cat.label_en, path: `/tools/${t.category}/` },
    { name: t.name, path: `/tools/${t.category}/${t.slug}/` },
  ]);

  const outboundUrl = t.affiliate_url || t.official_url;

  return (
    <article className="mx-auto max-w-4xl px-4 py-10">
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: jsonLd(toolSoftwareSchema(t)) }}
      />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: jsonLd(faqSchema(faqs)) }}
      />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: jsonLd(bc) }}
      />

      <nav className="text-sm text-gray-500 mb-4">
        <Link href="/" className="hover:text-brand-600">Home</Link> ·{" "}
        <Link href="/tools/" className="hover:text-brand-600">Tools</Link> ·{" "}
        <span className="capitalize">{cat.label_en}</span>
      </nav>

      <header className="mb-6">
        <div className="text-xs uppercase tracking-wide text-brand-600 mb-2">
          {cat.label_en} · {t.vendor} · v{t.version}
        </div>
        <h1 className="text-3xl md:text-4xl font-extrabold text-gray-900">
          {t.name}
        </h1>
        <p className="text-lg text-gray-600 mt-3">{t.description_en}</p>

        <div className="mt-5 flex flex-wrap gap-3">
          <a
            href={outboundUrl}
            target="_blank"
            rel="noopener sponsored"
            className="inline-flex items-center gap-2 rounded-md bg-brand-600 hover:bg-brand-700 text-white px-4 py-2 text-sm font-medium"
          >
            Visit official site →
          </a>
          <div className="inline-flex items-center gap-2 rounded-md bg-gray-100 text-gray-700 px-4 py-2 text-sm">
            {t.free_tier ? "Free tier available" : "Paid only"}
            {t.starting_price_usd > 0 && ` · from $${t.starting_price_usd}/mo`}
          </div>
        </div>
      </header>

      <div className="grid gap-4 md:grid-cols-2 mb-8">
        <div className="rounded-xl border border-gray-200 bg-white p-5">
          <h2 className="font-semibold mb-3">Key features</h2>
          <ul className="list-disc pl-5 space-y-1 text-sm text-gray-700">
            {t.key_features.map((f) => (
              <li key={f}>{f}</li>
            ))}
          </ul>
        </div>
        <div className="rounded-xl border border-gray-200 bg-white p-5">
          <h2 className="font-semibold mb-3">Best for</h2>
          <div className="flex flex-wrap gap-2">
            {t.best_for.map((b) => (
              <span
                key={b}
                className="text-xs bg-gray-100 text-gray-700 px-3 py-1 rounded-full"
              >
                {b}
              </span>
            ))}
          </div>
          <div className="mt-4 text-sm text-gray-600">
            Pricing model: <strong>{t.pricing_model}</strong>
          </div>
        </div>
      </div>

      {relatedPrompts.length > 0 && (
        <section className="mb-10">
          <h2 className="text-xl font-bold mb-3">Prompts that work great with {t.name}</h2>
          <div className="grid gap-3 md:grid-cols-2">
            {relatedPrompts.map((p) => (
              <Link
                key={p.slug}
                href={`/prompts/${p.category}/${p.slug}/`}
                className="rounded-lg border border-gray-200 bg-white p-3 hover:border-brand-500 transition"
              >
                <div className="font-semibold text-sm">{p.title_en}</div>
                <div className="text-xs text-gray-500 mt-1 line-clamp-2">
                  {p.prompt_en.slice(0, 110)}…
                </div>
              </Link>
            ))}
          </div>
        </section>
      )}

      <section className="mb-10">
        <h2 className="text-xl font-bold mb-3">FAQ</h2>
        <div className="space-y-3">
          {faqs.map((f) => (
            <details
              key={f.question}
              className="rounded-lg border border-gray-200 bg-white p-4"
            >
              <summary className="font-medium cursor-pointer">
                {f.question}
              </summary>
              <p className="text-gray-600 mt-2 text-sm">{f.answer}</p>
            </details>
          ))}
        </div>
      </section>

      <footer className="text-xs text-gray-500 border-t pt-4">
        Last updated: {t.last_updated} · Page version {t.version}
      </footer>
    </article>
  );
}
