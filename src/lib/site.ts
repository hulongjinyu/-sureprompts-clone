// Central site config. All domain-related strings are read from env
// so we can flip the actual domain in one place after the user provides it.

export const SITE = {
  // Filled at build time via `SITE_URL` env, else placeholder.
  url: process.env.SITE_URL || "https://YOUR_DOMAIN_PLACEHOLDER.com",
  name: process.env.SITE_NAME || "SurePrompts",
  tagline: "Ready-to-use AI prompts for video, image, music & writing.",
  description:
    "Curated, production-ready prompts for Sora, Veo, Midjourney, Suno, ChatGPT and more. Copy-paste and go.",
  // Locales for future i18n; kept small at MVP.
  locales: ["en", "ja", "de", "es", "pt"] as const,
  defaultLocale: "en" as const,
  // Social / ownership placeholders.
  twitter: "@sureprompts",
  contactEmail: "hello@YOUR_DOMAIN_PLACEHOLDER.com",
  // AdSense placeholder – replaced when user gives publisher id.
  adsensePublisherId: "ca-pub-XXXXXXXXXXXXXXXX",
};

export type SupportedLocale = (typeof SITE.locales)[number];

export const CATEGORIES = {
  video: {
    slug: "video",
    label_en: "Video",
    label_zh: "视频",
    description:
      "AI video generation prompts for Sora, Veo 3, Kling, Runway, Pika and more.",
  },
  image: {
    slug: "image",
    label_en: "Image",
    label_zh: "图像",
    description:
      "AI image generation prompts for Midjourney, Flux, DALL·E 3, Ideogram and more.",
  },
  music: {
    slug: "music",
    label_en: "Music",
    label_zh: "音乐",
    description:
      "AI music generation prompts for Suno, Udio, AIVA and other audio tools.",
  },
  writing: {
    slug: "writing",
    label_en: "Writing",
    label_zh: "写作",
    description:
      "AI writing prompts for ChatGPT, Claude, Gemini, DeepSeek and more.",
  },
} as const;

export type CategorySlug = keyof typeof CATEGORIES;
