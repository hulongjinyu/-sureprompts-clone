import type { Metadata } from "next";
import { SITE } from "@/lib/site";

export const metadata: Metadata = {
  title: "Privacy Policy",
  description: `Privacy policy for ${SITE.name}, covering cookies, analytics, and advertising practices.`,
};

export default function PrivacyPage() {
  return (
    <section className="mx-auto max-w-3xl px-4 py-12">
      <h1 className="text-3xl font-bold mb-6">Privacy Policy</h1>
      <p className="text-sm text-gray-500 mb-8">
        Last updated: {new Date().toISOString().slice(0, 10)}
      </p>

      <div className="space-y-6 text-gray-700 leading-relaxed">
        <p>
          {SITE.name} (“we”, “us”) respects your privacy. This page explains
          what data we collect and how we use it.
        </p>

        <h2 className="text-xl font-bold">1. Data we collect</h2>
        <p>
          We do not require accounts to browse the site. Standard server logs
          may record IP address, user-agent and referrer for security and
          analytics purposes.
        </p>

        <h2 className="text-xl font-bold">2. Cookies</h2>
        <p>
          We use privacy-friendly analytics and, once approved, Google
          AdSense. AdSense may set cookies to serve personalized ads. You can
          opt out via
          {" "}
          <a
            className="text-brand-600"
            href="https://www.google.com/settings/ads"
            target="_blank"
            rel="noopener noreferrer"
          >
            Google Ads Settings
          </a>
          {" "}or{" "}
          <a
            className="text-brand-600"
            href="https://www.aboutads.info/choices/"
            target="_blank"
            rel="noopener noreferrer"
          >
            aboutads.info
          </a>
          .
        </p>

        <h2 className="text-xl font-bold">3. Third-party services</h2>
        <ul className="list-disc pl-6 space-y-1">
          <li>Cloudflare (hosting/CDN)</li>
          <li>Google AdSense (advertising, pending approval)</li>
          <li>Google Analytics or Plausible (traffic analytics)</li>
          <li>Affiliate networks such as Impact / ShareASale for outbound tool links</li>
        </ul>

        <h2 className="text-xl font-bold">4. Your rights (GDPR / CCPA)</h2>
        <p>
          You can request access, correction, or deletion of any personal data
          we hold about you by emailing {" "}
          <a className="text-brand-600" href={`mailto:${SITE.contactEmail}`}>
            {SITE.contactEmail}
          </a>
          .
        </p>

        <h2 className="text-xl font-bold">5. Contact</h2>
        <p>
          Questions? Reach out at {" "}
          <a className="text-brand-600" href={`mailto:${SITE.contactEmail}`}>
            {SITE.contactEmail}
          </a>
          .
        </p>
      </div>
    </section>
  );
}
