import Link from "next/link";
import { CATEGORIES, SITE } from "@/lib/site";
import { getFeaturedPrompts, getFeaturedTools } from "@/lib/data";

export default function Home() {
  const featuredPrompts = getFeaturedPrompts(8);
  const featuredTools = getFeaturedTools(8);

  return (
    <>
      {/* Hero */}
      <section className="bg-gradient-to-b from-brand-50 to-white border-b border-gray-100">
        <div className="mx-auto max-w-6xl px-4 py-16 md:py-24 text-center">
          <h1 className="text-4xl md:text-5xl font-extrabold tracking-tight text-gray-900">
            Ready-to-use AI Prompts.
            <br />
            <span className="text-brand-600">Copy, paste, create.</span>
          </h1>
          <p className="mt-4 text-lg text-gray-600 max-w-2xl mx-auto">
            Curated prompt library for {" "}
            <strong>Sora, Veo 3, Kling, Midjourney, Suno, ChatGPT</strong> and
            more. Every prompt is tested, categorized, and free.
          </p>

          <form action="/prompts/" className="mt-8 max-w-xl mx-auto flex gap-2">
            <input
              name="q"
              placeholder="Search 200+ prompts..."
              className="flex-1 rounded-md border border-gray-300 px-4 py-3 focus:outline-none focus:ring-2 focus:ring-brand-500"
            />
            <button
              type="submit"
              className="rounded-md bg-brand-600 hover:bg-brand-700 text-white px-6 py-3 font-medium"
            >
              Search
            </button>
          </form>
        </div>
      </section>

      {/* Categories */}
      <section className="mx-auto max-w-6xl px-4 py-12">
        <h2 className="text-2xl font-bold mb-6">Explore by category</h2>
        <div className="grid gap-4 grid-cols-2 md:grid-cols-4">
          {Object.values(CATEGORIES).map((c) => (
            <Link
              key={c.slug}
              href={`/prompts/?category=${c.slug}`}
              className="rounded-xl border border-gray-200 p-6 hover:border-brand-500 hover:shadow-md transition text-center bg-white"
            >
              <div className="text-3xl mb-2">
                {c.slug === "video" && "🎬"}
                {c.slug === "image" && "🎨"}
                {c.slug === "music" && "🎵"}
                {c.slug === "writing" && "✍️"}
              </div>
              <div className="font-semibold">{c.label_en}</div>
              <div className="text-xs text-gray-500 mt-1 line-clamp-2">
                {c.description}
              </div>
            </Link>
          ))}
        </div>
      </section>

      {/* Featured prompts */}
      <section className="mx-auto max-w-6xl px-4 py-12">
        <div className="flex items-baseline justify-between mb-6">
          <h2 className="text-2xl font-bold">Featured prompts</h2>
          <Link href="/prompts/" className="text-brand-600 text-sm">
            See all →
          </Link>
        </div>
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          {featuredPrompts.map((p) => (
            <Link
              key={p.slug}
              href={`/prompts/${p.category}/${p.slug}/`}
              className="rounded-xl border border-gray-200 p-4 hover:shadow-md hover:border-brand-500 transition bg-white"
            >
              <div className="text-xs uppercase tracking-wide text-brand-600 mb-1">
                {p.category}
              </div>
              <div className="font-semibold text-gray-900 line-clamp-2">
                {p.title_en}
              </div>
              <p className="text-sm text-gray-600 line-clamp-3 mt-2">
                {p.prompt_en.slice(0, 110)}…
              </p>
            </Link>
          ))}
        </div>
      </section>

      {/* Featured tools */}
      <section className="mx-auto max-w-6xl px-4 py-12">
        <div className="flex items-baseline justify-between mb-6">
          <h2 className="text-2xl font-bold">Top AI tools</h2>
          <Link href="/tools/" className="text-brand-600 text-sm">
            See all →
          </Link>
        </div>
        <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
          {featuredTools.map((t) => (
            <Link
              key={t.slug}
              href={`/tools/${t.category}/${t.slug}/`}
              className="rounded-xl border border-gray-200 p-4 hover:shadow-md hover:border-brand-500 transition bg-white"
            >
              <div className="flex items-center justify-between mb-2">
                <div className="font-semibold">{t.name}</div>
                <div className="text-xs text-gray-500">{t.vendor}</div>
              </div>
              <p className="text-sm text-gray-600 line-clamp-3">
                {t.description_en}
              </p>
            </Link>
          ))}
        </div>
      </section>

      {/* Trust strip */}
      <section className="mx-auto max-w-6xl px-4 py-12 text-center">
        <p className="text-sm text-gray-500">
          Prompts translated & structured with human curation. Compatibility
          verified against each tool&apos;s public capabilities.
        </p>
      </section>
    </>
  );
}
