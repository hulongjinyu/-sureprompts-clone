import type { Metadata } from "next";
import { getAllPrompts } from "@/lib/data";
import PromptFilter from "@/components/PromptFilter";

export const metadata: Metadata = {
  title: "AI Prompt Library — 200+ ready-to-use prompts",
  description:
    "Browse curated AI prompts for video, image, music and writing. Filter by category, copy-paste to your favorite AI tool.",
};

export default function PromptsIndex() {
  const prompts = getAllPrompts();
  return (
    <section className="mx-auto max-w-6xl px-4 py-12">
      <div className="mb-8">
        <h1 className="text-3xl md:text-4xl font-bold">AI Prompt Library</h1>
        <p className="text-gray-600 mt-2">
          {prompts.length} hand-curated prompts across video, image, music and
          writing.
        </p>
      </div>
      <PromptFilter prompts={prompts} />
    </section>
  );
}
