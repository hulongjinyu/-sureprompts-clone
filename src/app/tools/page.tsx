import type { Metadata } from "next";
import { getAllTools } from "@/lib/data";
import ToolFilter from "@/components/ToolFilter";

export const metadata: Metadata = {
  title: "AI Tool Directory — 40+ top AI generators",
  description:
    "Directory of the top AI video, image, music and writing tools. Compare pricing, features, and find compatible prompts.",
};

export default function ToolsIndex() {
  const tools = getAllTools();
  return (
    <section className="mx-auto max-w-6xl px-4 py-12">
      <div className="mb-8">
        <h1 className="text-3xl md:text-4xl font-bold">AI Tool Directory</h1>
        <p className="text-gray-600 mt-2">
          {tools.length} top-tier AI tools across video, image, music and
          writing.
        </p>
      </div>
      <ToolFilter tools={tools} />
    </section>
  );
}
