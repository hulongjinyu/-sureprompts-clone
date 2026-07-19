"""Populate compatible_prompt_slugs on tools.json via reverse index from prompts.compatible_tools."""
import json, random
random.seed(42)

with open("/app/data/所有对话/主对话/海外AI提示词站/src/data/tools.json","r",encoding="utf-8") as f:
    tools = json.load(f)
with open("/app/data/所有对话/主对话/海外AI提示词站/src/data/prompts.json","r",encoding="utf-8") as f:
    prompts = json.load(f)

# reverse index: tool_slug -> [prompt_slug]
rev = {}
for p in prompts:
    for t in p.get("compatible_tools", []):
        rev.setdefault(t, []).append(p["slug"])

updated = 0
for tool in tools:
    slug = tool["slug"]
    if slug in rev:
        # pick up to 6 diverse prompts
        pool = rev[slug]
        # try to sample across sub_categories for diversity
        by_sub = {}
        for ps in pool:
            for pr in prompts:
                if pr["slug"] == ps:
                    by_sub.setdefault(pr["sub_category"], []).append(ps)
                    break
        picked = []
        # round-robin from each sub
        subs = list(by_sub.keys())
        idx = {s:0 for s in subs}
        while len(picked) < 6 and any(idx[s] < len(by_sub[s]) for s in subs):
            for s in subs:
                if idx[s] < len(by_sub[s]) and len(picked) < 6:
                    picked.append(by_sub[s][idx[s]])
                    idx[s] += 1
        tool["compatible_prompt_slugs"] = picked
        if picked:
            updated += 1

with open("/app/data/所有对话/主对话/海外AI提示词站/src/data/tools.json","w",encoding="utf-8") as f:
    json.dump(tools, f, ensure_ascii=False, indent=2)

print("updated", updated, "tools; tool with prompts sample:")
for t in tools:
    if t["compatible_prompt_slugs"]:
        print(" ", t["slug"], "->", t["compatible_prompt_slugs"])
        break
print("total tools with prompts:", sum(1 for t in tools if t["compatible_prompt_slugs"]))
