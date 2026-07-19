import type { Metadata } from "next";
import { SITE } from "@/lib/site";

export const metadata: Metadata = {
  title: "About Us",
  description: `${SITE.name} is an independent library of ready-to-use AI prompts and a curated tool directory.`,
};

export default function AboutPage() {
  return (
    <section className="mx-auto max-w-3xl px-4 py-12 prose prose-gray">
      <h1 className="text-3xl font-bold">About {SITE.name}</h1>
      <p>
        {SITE.name} is an independent, community-driven library of ready-to-use
        AI prompts for video, image, music and writing tools. We test each
        prompt with real AI tools and publish only what actually works.
      </p>
      <h2 className="mt-8 text-xl font-bold">What we do</h2>
      <ul className="list-disc pl-6">
        <li>Hand-craft and translate prompts across multiple languages.</li>
        <li>Maintain an up-to-date directory of AI generators.</li>
        <li>Publish tutorials & prompt-engineering guides on the blog.</li>
      </ul>
      <h2 className="mt-8 text-xl font-bold">How we make money</h2>
      <p>
        We run non-intrusive display ads and, on some tool pages, participate
        in affiliate programs. This does not influence which tools we list —
        every entry is added on merit. Prices, features and links are checked
        regularly, but please confirm on the vendor’s official site before
        purchasing.
      </p>
      <h2 className="mt-8 text-xl font-bold">Contact</h2>
      <p>
        Feedback, corrections, take-down requests? Email{" "}
        <a href={`mailto:${SITE.contactEmail}`}>{SITE.contactEmail}</a>.
      </p>
    </section>
  );
}
