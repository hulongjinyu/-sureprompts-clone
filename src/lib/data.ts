import promptsData from "@/data/prompts.json";
import toolsData from "@/data/tools.json";
import { CategorySlug } from "./site";

export interface Prompt {
  slug: string;
  title_en: string;
  title_zh: string;
  category: CategorySlug;
  sub_category: string;
  prompt_en: string;
  prompt_zh: string;
  compatible_tools: string[];
  aspect_ratio: string;
  duration: string;
  difficulty: "beginner" | "intermediate" | "advanced";
  tags: string[];
  preview_urls: string[];
  version: string;
  last_updated: string;
}

export interface Tool {
  slug: string;
  name: string;
  vendor: string;
  category: CategorySlug;
  official_url: string;
  affiliate_url: string;
  pricing_model: string;
  starting_price_usd: number;
  free_tier: boolean;
  description_en: string;
  key_features: string[];
  best_for: string[];
  compatible_prompt_slugs: string[];
  logo_url: string;
  screenshot_urls: string[];
  last_updated: string;
  version: string;
}

const prompts = promptsData as Prompt[];
const tools = toolsData as Tool[];

export function getAllPrompts(): Prompt[] {
  return prompts;
}

export function getPromptsByCategory(category: CategorySlug): Prompt[] {
  return prompts.filter((p) => p.category === category);
}

export function getPromptBySlug(
  category: string,
  slug: string
): Prompt | undefined {
  return prompts.find((p) => p.category === category && p.slug === slug);
}

export function getAllTools(): Tool[] {
  return tools;
}

export function getToolsByCategory(category: CategorySlug): Tool[] {
  return tools.filter((t) => t.category === category);
}

export function getToolBySlug(
  category: string,
  slug: string
): Tool | undefined {
  return tools.find((t) => t.category === category && t.slug === slug);
}

export function getToolsForPrompt(prompt: Prompt): Tool[] {
  return tools.filter((t) => prompt.compatible_tools.includes(t.slug));
}

export function getPromptsForTool(tool: Tool, limit = 6): Prompt[] {
  // First try declared compatibility; then fall back to same-category top prompts.
  const declared = prompts.filter((p) => p.compatible_tools.includes(tool.slug));
  if (declared.length >= limit) return declared.slice(0, limit);

  const filler = prompts.filter(
    (p) => p.category === tool.category && !declared.some((d) => d.slug === p.slug)
  );
  return [...declared, ...filler].slice(0, limit);
}

/**
 * Returns the top N "featured" prompts (used on the homepage).
 * We simply take the first prompts per category for now – can swap to a
 * curated list later once we have quality metrics.
 */
export function getFeaturedPrompts(limit = 8): Prompt[] {
  return prompts.slice(0, limit);
}

export function getFeaturedTools(limit = 8): Tool[] {
  return tools.slice(0, limit);
}
