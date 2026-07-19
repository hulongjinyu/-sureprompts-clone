import type { Metadata } from "next";
import { SITE } from "@/lib/site";

export const metadata: Metadata = {
  title: "Contact",
  description: `Get in touch with the ${SITE.name} team for feedback, corrections or partnerships.`,
};

export default function ContactPage() {
  return (
    <section className="mx-auto max-w-2xl px-4 py-12">
      <h1 className="text-3xl font-bold mb-4">Contact</h1>
      <p className="text-gray-700 mb-6">
        Feedback, corrections, DMCA notices, or partnership enquiries — we
        answer everything within 3 business days.
      </p>
      <div className="rounded-xl border border-gray-200 bg-white p-6">
        <div className="font-semibold mb-1">Email</div>
        <a
          className="text-brand-600 text-lg"
          href={`mailto:${SITE.contactEmail}`}
        >
          {SITE.contactEmail}
        </a>
        <div className="text-sm text-gray-500 mt-4">
          Please include the URL of the page you are referring to for the
          fastest response.
        </div>
      </div>
    </section>
  );
}
