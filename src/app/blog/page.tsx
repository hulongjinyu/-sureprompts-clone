import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Blog — AI Prompt Engineering Tips",
  description:
    "Guides, tutorials and industry updates on AI prompt engineering, video generation, image models and more.",
};

export default function BlogIndex() {
  return (
    <section className="mx-auto max-w-4xl px-4 py-12">
      <h1 className="text-3xl md:text-4xl font-bold mb-3">Blog</h1>
      <p className="text-gray-600 mb-8">
        Long-form guides and prompt-engineering tutorials — coming soon.
      </p>

      <div className="rounded-xl border border-dashed border-gray-300 bg-gray-50 p-10 text-center text-gray-500">
        <div className="text-lg font-semibold text-gray-700">
          Blog posts land here in the next drop
        </div>
        <p className="text-sm mt-2">
          Planned topics: “How to write a killer Sora 2 prompt”, “Kling vs Veo
          3 head-to-head”, “Best free AI music tools”, …
        </p>
      </div>
    </section>
  );
}
