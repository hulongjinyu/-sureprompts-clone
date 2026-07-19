import { SITE } from "./site";
import type { Prompt, Tool } from "./data";

// Build canonical URL from a path fragment.
export function absUrl(path: string): string {
  const p = path.startsWith("/") ? path : `/${path}`;
  // trailing slash to match next.config trailingSlash: true
  const withSlash = p.endsWith("/") ? p : `${p}/`;
  return `${SITE.url.replace(/\/$/, "")}${withSlash}`;
}

// --- Schema.org helpers --------------------------------------------------

export function organizationSchema() {
  return {
    "@context": "https://schema.org",
    "@type": "Organization",
    name: SITE.name,
    url: SITE.url,
    logo: absUrl("/logo.png"),
  };
}

export function websiteSchema() {
  return {
    "@context": "https://schema.org",
    "@type": "WebSite",
    name: SITE.name,
    url: SITE.url,
    potentialAction: {
      "@type": "SearchAction",
      target: {
        "@type": "EntryPoint",
        urlTemplate: `${SITE.url}/prompts/?q={search_term_string}`,
      },
      "query-input": "required name=search_term_string",
    },
  };
}

export function breadcrumbSchema(
  items: { name: string; path: string }[]
) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: items.map((it, i) => ({
      "@type": "ListItem",
      position: i + 1,
      name: it.name,
      item: absUrl(it.path),
    })),
  };
}

/**
 * HowTo schema for prompt detail pages – Google likes seeing "steps" so we
 * emit "Copy the prompt" / "Paste into the tool" / "Adjust parameters".
 */
export function promptHowToSchema(prompt: Prompt) {
  const path = `/prompts/${prompt.category}/${prompt.slug}`;
  return {
    "@context": "https://schema.org",
    "@type": "HowTo",
    name: `How to use "${prompt.title_en}" prompt`,
    description: `Ready-to-use ${prompt.category} prompt for ${prompt.compatible_tools.join(", ")}.`,
    url: absUrl(path),
    step: [
      {
        "@type": "HowToStep",
        name: "Copy the prompt",
        text: `Click the "Copy" button to copy the full prompt to your clipboard.`,
      },
      {
        "@type": "HowToStep",
        name: "Paste into your AI tool",
        text: `Open one of the compatible tools (${prompt.compatible_tools.join(", ")}) and paste the prompt.`,
      },
      {
        "@type": "HowToStep",
        name: "Adjust parameters",
        text: `Aspect ratio ${prompt.aspect_ratio}, duration ${prompt.duration}. Tweak to fit your use-case.`,
      },
    ],
  };
}

export function promptArticleSchema(prompt: Prompt) {
  const path = `/prompts/${prompt.category}/${prompt.slug}`;
  return {
    "@context": "https://schema.org",
    "@type": "Article",
    headline: prompt.title_en,
    description: prompt.prompt_en.slice(0, 155),
    author: { "@type": "Organization", name: SITE.name },
    publisher: {
      "@type": "Organization",
      name: SITE.name,
      logo: { "@type": "ImageObject", url: absUrl("/logo.png") },
    },
    datePublished: prompt.last_updated,
    dateModified: prompt.last_updated,
    mainEntityOfPage: absUrl(path),
    inLanguage: "en",
    keywords: prompt.tags.join(", "),
  };
}

export function faqSchema(items: { question: string; answer: string }[]) {
  return {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: items.map((it) => ({
      "@type": "Question",
      name: it.question,
      acceptedAnswer: { "@type": "Answer", text: it.answer },
    })),
  };
}

export function toolSoftwareSchema(tool: Tool) {
  return {
    "@context": "https://schema.org",
    "@type": "SoftwareApplication",
    name: tool.name,
    applicationCategory: `${tool.category} generation`,
    operatingSystem: "Web",
    description: tool.description_en,
    url: tool.official_url,
    offers: {
      "@type": "Offer",
      price: tool.starting_price_usd,
      priceCurrency: "USD",
      availability: "https://schema.org/InStock",
    },
  };
}

// Small helper for rendering JSON-LD as a <script> body.
export function jsonLd(schema: unknown): string {
  return JSON.stringify(schema).replace(/</g, "\\u003c");
}
