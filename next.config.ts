import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Static export for Cloudflare Pages / Netlify / GitHub Pages
  output: "export",
  images: {
    unoptimized: true,
  },
  trailingSlash: true,
  // env for site config (real domain filled in later)
  env: {
    SITE_URL: process.env.SITE_URL || "https://YOUR_DOMAIN_PLACEHOLDER.com",
    SITE_NAME: process.env.SITE_NAME || "SurePrompts",
  },
};

export default nextConfig;
