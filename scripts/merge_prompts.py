"""Merge dance (100) + others (100) into final src/data/prompts.json"""
import json
from collections import Counter

with open("/app/data/所有对话/主对话/海外AI提示词站/_dance_en.json","r",encoding="utf-8") as f:
    dance = json.load(f)
with open("/app/data/所有对话/主对话/海外AI提示词站/_others_en.json","r",encoding="utf-8") as f:
    others = json.load(f)

all_prompts = dance + others

# validate
assert len(all_prompts) == 200, f"Got {len(all_prompts)}"
slugs = [p["slug"] for p in all_prompts]
assert len(set(slugs)) == 200, "slug collision"

subs = Counter(p["sub_category"] for p in all_prompts)
print("subcategory counts:", subs)
print("total:", len(all_prompts))
print("unique slugs:", len(set(slugs)))

# save to final location
out = "/app/data/所有对话/主对话/海外AI提示词站/src/data/prompts.json"
with open(out,"w",encoding="utf-8") as f:
    json.dump(all_prompts, f, ensure_ascii=False, indent=2)
print("wrote", out)
