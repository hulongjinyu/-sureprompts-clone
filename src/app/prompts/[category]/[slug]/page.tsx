import { notFound } from "next/navigation";
import Link from "next/link";
import type { Metadata } from "next";
import {
  getAllPrompts,
  getPromptBySlug,
  getToolsForPrompt,
} from "@/lib/data";
import { CATEGORIES } from "@/lib/site";
import CopyButton from "@/components/CopyButton";
import {
  breadcrumbSchema,
  faqSchema,
  jsonLd,
  promptArticleSchema,
  promptHowToSchema,
} from "@/lib/seo";

interface Params {
  category: string;
  slug: string;
}

// Static params for Next.js `output: 'export'`
export function generateStaticParams() {
  return getAllPrompts().map((p) => ({
    category: p.category,
    slug: p.slug,
  }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<Params>;
}): Promise<Metadata> {
  const { category, slug } = await params;
  const p = getPromptBySlug(category, slug);
  if (!p) return { title: "Prompt not found" };
  return {
    title: `${p.title_en} — AI Prompt`,
    description: p.prompt_en.slice(0, 155),
    alternates: {
      canonical: `/prompts/${p.category}/${p.slug}/`,
    },
    openGraph: {
      title: p.title_en,
      description: p.prompt_en.slice(0, 155),
      type: "article",
    },
  };
}

export default async function PromptDetail({
  params,
}: {
  params: Promise<Params>;
}) {
  const { category, slug } = await params;
  const p = getPromptBySlug(category, slug);
  if (!p) notFound();

  const cat = CATEGORIES[p.category];
  const tools = getToolsForPrompt(p);

  const faqs = [
    {
      question: `What is the "${p.title_en}" prompt for?`,
      answer: `It's a ready-to-use ${p.category} prompt (${p.sub_category.replace(/-/g, " ")}), optimized for tools like ${p.compatible_tools.join(", ")}. Copy it and paste into your AI tool of choice.`,
    },
    {
      question: "Which AI tools are compatible?",
      answer: `This prompt has been tested to work well with: ${p.compatible_tools.join(", ")}. Results may vary depending on the model version.`,
    },
    {
      question: "Can I use this prompt commercially?",
      answer:
        "Yes. The prompt text itself is free to use. Commercial usage of the AI output depends on the tool's own license — please check each vendor's terms.",
    },
    {
      question: "How do I adjust aspect ratio or duration?",
      answer: `Default recommendation is ${p.aspect_ratio} and ${p.duration}. You can edit these parameters or add tool-specific flags in the prompt.`,
    },
  ];

  const bc = breadcrumbSchema([
    { name: "Home", path: "/" },
    { name: "Prompts", path: "/prompts/" },
    { name: cat.label_en, path: `/prompts/${p.category}/` },
    { name: p.title_en, path: `/prompts/${p.category}/${p.slug}/` },
  ]);

  return (
    <article className="mx-auto max-w-4xl px-4 py-10">
      {/* JSON-LD */}
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: jsonLd(promptArticleSchema(p)) }}
      />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: jsonLd(promptHowToSchema(p)) }}
      />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: jsonLd(faqSchema(faqs)) }}
      />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: jsonLd(bc) }}
      />

      {/* Breadcrumb */}
      <nav className="text-sm text-gray-500 mb-4">
        <Link href="/" className="hover:text-brand-600">Home</Link> ·{" "}
        <Link href="/prompts/" className="hover:text-brand-600">Prompts</Link> ·{" "}
        <span className="capitalize">{cat.label_en}</span>
      </nav>

      <header className="mb-6">
        <div className="text-xs uppercase tracking-wide text-brand-600 mb-2">
          {cat.label_en} · {p.sub_category.replace(/-/g, " ")} · v{p.version}
        </div>
        <h1 className="text-3xl md:text-4xl font-extrabold text-gray-900">
          {p.title_en}
        </h1>
        <p className="text-gray-600 mt-2 text-lg">{p.title_zh}</p>
      </header>

      {/* Effect preview placeholder */}
      <div className="mb-6 rounded-xl border border-dashed border-gray-300 bg-gray-50 h-56 grid place-items-center text-gray-400 text-sm">
        Effect preview coming soon (video / image sample will be embedded here)
      </div>

      {/* Prompt body */}
      <section className="rounded-xl border border-gray-200 bg-white p-5 mb-8">
        <div className="flex items-center justify-between mb-3">
          <h2 className="font-semibold">Prompt (English)</h2>
          <CopyButton text={p.prompt_en} />
        </div>
        <div className="prompt-body text-gray-800">{p.prompt_en}</div>
      </section>

      <details className="mb-8 rounded-xl border border-gray-200 bg-white p-5">
        <summary className="cursor-pointer font-semibold">
          Original Chinese prompt (原始中文提示词)
        </summary>
        <div className="prompt-body text-gray-800 mt-3">{p.prompt_zh}</div>
      </details>

      {/* Parameters */}
      <section className="mb-8">
        <h2 className="text-xl font-bold mb-3">Recommended parameters</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
          <ParamCard label="Aspect ratio" value={p.aspect_ratio} />
          <ParamCard label="Duration" value={p.duration} />
          <ParamCard label="Difficulty" value={p.difficulty} />
          <ParamCard label="Version" value={`v${p.version}`} />
        </div>
      </section>

      {/* Compatible tools */}
      {tools.length > 0 && (
        <section className="mb-8">
          <h2 className="text-xl font-bold mb-3">Works well with</h2>
          <div className="grid gap-3 md:grid-cols-3">
            {tools.map((t) => (
              <Link
                key={t.slug}
                href={`/tools/${t.category}/${t.slug}/`}
                className="rounded-lg border border-gray-200 p-3 hover:border-brand-500 transition bg-white"
              >
                <div className="font-semibold">{t.name}</div>
                <div className="text-xs text-gray-500">{t.vendor}</div>
              </Link>
            ))}
          </div>
        </section>
      )}

      {/* Tags */}
      {p.tags.length > 0 && (
        <section className="mb-10">
          <h2 className="text-xl font-bold mb-3">Tags</h2>
          <div className="flex flex-wrap gap-2">
            {p.tags.map((t) => (
              <span
                key={t}
                className="text-xs bg-gray-100 text-gray-700 px-3 py-1 rounded-full"
              >
                #{t}
              </span>
            ))}
          </div>
        </section>
      )}

      {/* FAQ */}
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
        Last updated: {p.last_updated} · Prompt version {p.version}
      </footer>
    </article>
  );
}

function ParamCard({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-lg border border-gray-200 bg-white p-3">
      <div className="text-xs text-gray-500">{label}</div>
      <div className="font-semibold mt-0.5 capitalize">{value}</div>
    </div>
  );
}
