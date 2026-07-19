"""Generate 100 mini_pet_dance English prompts via mood x action matrix."""
import json, re, os

RAW = "/app/data/所有对话/主对话/海外AI提示词站/_raw_prompts.json"

# 10 mood -> English mood short + English scene block
MOOD_MAP = {
    "气氛轻松愉快": {
        "en_mood": "playful and easy-going, guaranteed to make viewers smile",
        "scene_en": "on an empty tarmac roadside sidewalk at night, with a curbstone of round cobblestones — each pebble looks fist-sized next to the kittens — distant street lamps line up into golden bokeh dots and occasional car headlights streak past into blurred light trails",
        "extra_en": "One cobblestone looks like a small watermelon compared to the tiny kittens, exaggerating the miniature scale. Frontal medium shot at eye level, camera placed on the ground for a low ground-view angle, 9:16 vertical composition with the kittens centered occupying one-third of the frame height. Warm yellow street-lamp key light with cool blue distant car-light fill, soft contrast."
    },
    "萌到犯规": {
        "en_mood": "cuteness-overload, illegally adorable",
        "scene_en": "on the curbstone of a coastal road at dawn, the pebbles egg-sized next to the tiny kittens, sea-fog blue-purple gradient sky in the background, a lighthouse blinking softly in the distance",
        "extra_en": "Slow orbit push-in for the first two seconds, then locked-off frontal medium-close shot, 9:16 vertical, kittens dead-center. Cool cyan ambient light plus a warm rim from the lighthouse, cinematic contrast."
    },
    "充满活力的欢乐感": {
        "en_mood": "full-energy, joyful vibe",
        "scene_en": "beside a school playground running track late at night, standing on the springy rubber surface, floodlights turned to half power creating soft pools of light, the white lane lines look like giant highways next to the palm-sized kittens",
        "extra_en": "Handheld-style low tracking shot moving from left to right, 9:16 vertical, kittens on the golden-ratio point. Cool sports-field white light with a warm accent from the corner floodlight, punchy contrast."
    },
    "治愈系": {
        "en_mood": "healing and heartwarming",
        "scene_en": "on an old-town stone-slab alley after a rain shower, tiny puddles on the slabs reflect neon signs and warm shop lights, moisture in the air, a single wet leaf near the kittens looks as big as a rug",
        "extra_en": "Static low-angle medium shot, camera at ground level, 9:16 vertical, kittens centered. Warm tungsten shop-light key with a cool reflected fill from the puddles, gentle high-key mood."
    },
    "带点小调皮": {
        "en_mood": "cute and just a little mischievous",
        "scene_en": "on the cement ground next to a park bench at night, fallen leaves and a discarded bottle cap scattered around scaled to the size of dinner plates and manhole covers relative to the mini kittens, moonlight filtering through the leaves",
        "extra_en": "Camera dollies in slowly from a wide to a medium close, 9:16 vertical, kittens slightly off-center. Silvery moonlight key with a warm sodium park-lamp fill, medium contrast."
    },
    "甜蜜温馨": {
        "en_mood": "sweet and warm, like two inseparable little buddies",
        "scene_en": "on the cobblestone path at the entrance of a residential complex before dawn, one cobblestone reaching up to the kittens' bellies, a street lamp casting warm light straight down from above, a fallen pine cone nearby almost half the height of the kittens for extreme scale contrast",
        "extra_en": "Opening two-second push-in from medium to close, highlighting the kittens stepping toward camera. Cinematic LUT: teal shadows, warm-yellow highlights, subtle film grain. 9:16 vertical. Both kittens wear tiny colorful bell collars."
    },
    "元气满满": {
        "en_mood": "brimming with energy and morning spirit",
        "scene_en": "on the sidewalk tiles of a pedestrian overpass at night, the tile grout lines looking like long highways relative to the mini kittens, city skyline glittering in the background with traffic lights blinking below",
        "extra_en": "Static frontal medium shot at eye level, 9:16 vertical, kittens centered. Cool blue-white LED lamp key with warm amber neon fill from the city below, crisp contrast."
    },
    "有点酷酷的": {
        "en_mood": "a little bit cool and confident",
        "scene_en": "in the corner of a deep-night parking lot on the raw cement floor, a single flickering fluorescent tube overhead, a discarded bottle cap and a chalk line on the ground looking gigantic next to the palm-sized kittens",
        "extra_en": "Low slow-tracking dolly from the side, 9:16 vertical, kittens slightly off-center in rule-of-thirds. Cold fluorescent key light with a moody blue fill, high contrast noir feel."
    },
    "像偶像练习生第一天": {
        "en_mood": "like idol trainees on their debut day, nervous yet radiant",
        "scene_en": "on the wooden planks of a seaside boardwalk, standing in the gap between two boards, sea breeze visible on their fur, distant waves out of focus, moonlight silvering the wet wood",
        "extra_en": "Slight handheld sway with a slow push-in, 9:16 vertical, kittens dead-center. Cool moonlight key with a warm boardwalk-lamp accent from behind, medium contrast."
    },
    "路人偶然拍到的惊喜": {
        "en_mood": "the surprising feeling of a passerby's accidental capture, real and heart-tugging",
        "scene_en": "on the cobblestone sidewalk of a small alley, a fallen tree twig lying on the ground looking like a horizontal log relative to the kittens, distant car headlights stretched into long streaks",
        "extra_en": "First second is an empty establishing shot, kittens enter frame in the second second. Subtle push and pan to guide viewer focus. 9:16 vertical. Clean crisp night look, street lamps controlled below clipping, fur retains detail in shadows."
    },
}

ACTIONS_EN = {
    # (idx_start, idx_end, action_zh, action_en, sub_category, action_key)
    "同步节拍双人舞": {
        "en": "Both kittens stand on their hind legs and sway side to side in perfect sync with an invisible beat, front paws raising and dropping together on rhythm, tails flicking to the same tempo",
        "action_key": "sync-beat-duo-dance",
        "kw": "sync duo dance"
    },
    "扭腰摇摆": {
        "en": "Both kittens stand upright and rock their hips in small circles, front paws swinging close to the body, heads bobbing gently to the beat",
        "action_key": "hip-swing-groove",
        "kw": "hip swing"
    },
    "挥手打招呼": {
        "en": "Both kittens raise one front paw and wave enthusiastically toward the camera, alternating left and right paws while tilting their heads adorably",
        "action_key": "waving-hello",
        "kw": "waving hello"
    },
    "比心动作": {
        "en": "Both kittens form a tiny heart shape with their front paws pressed together in front of their chests, eyes shy and sweet, heads tilting slightly to one side",
        "action_key": "finger-heart-pose",
        "kw": "finger heart"
    },
    "转身回头杀": {
        "en": "Both kittens turn their backs to the camera, then whip their heads around for a signature over-the-shoulder glance, eyes locking with the lens for a beat",
        "action_key": "turn-and-glance",
        "kw": "over-the-shoulder"
    },
    "蹦跳活泼段": {
        "en": "Both kittens bounce up and down on their hind legs like tiny pop stars, all four paws briefly leaving the ground on each hop, tails flying up on the peak of every jump",
        "action_key": "bouncy-jumps",
        "kw": "bouncy jumps"
    },
    "侧身交叉步": {
        "en": "Both kittens perform a small side-crossing step routine, one hind paw crossing over the other left then right, front paws mirroring the motion for a mini choreography",
        "action_key": "cross-step-shuffle",
        "kw": "cross step"
    },
    "举手欢呼庆祝": {
        "en": "Both kittens throw both front paws high into the air in a celebratory cheer, mouths opening in a silent 'yay!', tails standing straight up",
        "action_key": "celebration-cheer",
        "kw": "cheer celebration"
    },
    "慢动作萌态特写": {
        "en": "Slow-motion close-up on both kittens as their fur ripples in a tiny breeze, eyes blinking in dreamy slow-mo, one paw slowly rising for a shy wave",
        "action_key": "slow-mo-cute-closeup",
        "kw": "slow motion close up"
    },
    "结尾定格 pose": {
        "en": "In the final second both kittens strike a symmetrical freeze-frame pose (front paws touching in the middle), eyes locked straight into the camera, image freezes",
        "action_key": "closing-freeze-pose",
        "kw": "freeze pose ending"
    },
}

ENDING_EN = ("Photorealistic cinematography, ultra-clear 4K quality, every strand of fur crisp, moist glossy eyes, "
             "smooth natural motion with no glitches, dramatic scale contrast, believable miniature realism. "
             "Duration 10s at 30fps, vertical 9:16 mobile short-video ratio, no subtitles, no watermark, no text overlay, "
             "clean natural freeze at the end.")

STYLING_ENDINGS = {
    # extras per action for variety
}

def parse_name(name_zh: str):
    # e.g. "同步节拍双人舞 · 第1条 · 气氛轻松愉快，看"
    parts = [p.strip() for p in name_zh.split("·")]
    action_zh = parts[0]
    num = re.search(r"\d+", parts[1]).group() if len(parts) > 1 else ""
    mood_zh_prefix = parts[2] if len(parts) > 2 else ""
    return action_zh, int(num), mood_zh_prefix

def find_mood(prompt_zh: str):
    for zh in MOOD_MAP:
        if zh in prompt_zh:
            return zh
    # try to detect softer variants
    if "气氛轻松愉快" in prompt_zh or "嘴角上扬" in prompt_zh:
        return "气氛轻松愉快"
    return "气氛轻松愉快"

def slugify(s):
    return re.sub(r"[^a-z0-9-]+", "", s.lower().replace(" ", "-"))

def build_prompt_en(action_key: str, mood_zh: str, styling: str = "", opening: str = ""):
    action = ACTIONS_EN[action_key]["en"]
    mm = MOOD_MAP[mood_zh]
    scene = mm["scene_en"]
    extra = mm["extra_en"]
    core = (
        "Two palm-sized miniature kittens (a fluffy pure-white long-haired one on the left and "
        "a golden-orange tabby short-haired one on the right), only about 8 cm tall, "
        "as tiny as newborn kittens just turned one month old, standing upright on their hind legs like humans, "
        f"{scene}, dancing to a hidden beat. "
        f"{extra} "
        f"{opening} "
        f"{styling} "
        f"Action detail: {action}. "
        f"Overall mood: {mm['en_mood']}. "
        f"{ENDING_EN}"
    ).strip()
    core = re.sub(r"\s{2,}", " ", core)
    return core

def build_title(action_key: str, mood_zh: str, idx: int):
    mood_short = {
        "气氛轻松愉快": "Playful",
        "萌到犯规": "Ultra-Cute",
        "充满活力的欢乐感": "High-Energy",
        "治愈系": "Healing",
        "带点小调皮": "Mischievous",
        "甜蜜温馨": "Sweet",
        "元气满满": "Genki",
        "有点酷酷的": "Cool",
        "像偶像练习生第一天": "Trainee Debut",
        "路人偶然拍到的惊喜": "Passerby Surprise",
    }[mood_zh]
    verb = {
        "同步节拍双人舞": "Sync-Beat Duo Dance",
        "扭腰摇摆": "Hip-Sway Groove",
        "挥手打招呼": "Waving Hello",
        "比心动作": "Finger-Heart Pose",
        "转身回头杀": "Turnaround Glance",
        "蹦跳活泼段": "Bouncy Jump Combo",
        "侧身交叉步": "Cross-Step Shuffle",
        "举手欢呼庆祝": "Cheer Celebration",
        "慢动作萌态特写": "Slow-Mo Cute Close-Up",
        "结尾定格 pose": "Freeze-Pose Ending",
    }
    # find action_zh
    zh_key = None
    for k in verb:
        if k == action_key: zh_key = k; break
    verb_en = verb[zh_key] if zh_key else "Dance Move"
    return f"Miniature Kitten Duo {verb_en} — {mood_short} Vibes"

def zh_extract_action(action_zh):
    return action_zh

# Additional styling extracted per prompt (open/close/pushzoom/lut etc.)
def styling_from_zh(prompt_zh: str) -> str:
    hints = []
    if "开场 2 秒推近" in prompt_zh or "开场 2 秒推近镜头" in prompt_zh:
        hints.append("Opening two-second push-in from medium to close-up to highlight the kittens approaching camera.")
    if "第 1 秒空场" in prompt_zh:
        hints.append("First second is an empty establishing shot; kittens step into frame at second two, with subtle push and pan guiding the viewer.")
    if "电影感 LUT" in prompt_zh:
        hints.append("Cinematic LUT with teal shadows and warm-yellow highlights, subtle film grain.")
    if "干净通透夜景" in prompt_zh:
        hints.append("Clean crisp night look, street lamps kept below clipping, fur detail preserved in shadows.")
    if "彩色小铃铛" in prompt_zh:
        hints.append("Both kittens wear tiny colorful bell collars.")
    if "迷你小耳机" in prompt_zh:
        hints.append("Both kittens wear tiny DJ-style mini headphones.")
    if "迷你小墨镜" in prompt_zh:
        hints.append("Both kittens wear tiny sunglasses.")
    if "小蝴蝶结" in prompt_zh:
        hints.append("Both kittens wear tiny bow-ties on their heads.")
    if "迷你小背包" in prompt_zh:
        hints.append("Both kittens carry tiny backpacks.")
    if "迷你围巾" in prompt_zh or "小围巾" in prompt_zh:
        hints.append("Both kittens wear tiny wool scarves.")
    if "迷你小披风" in prompt_zh:
        hints.append("Both kittens wear tiny superhero capes.")
    if "迷你花环" in prompt_zh:
        hints.append("Both kittens wear tiny flower crowns.")
    if "迷你 T 恤" in prompt_zh or "迷你T恤" in prompt_zh:
        hints.append("Both kittens wear tiny matching T-shirts.")
    if "迷你毛线帽" in prompt_zh:
        hints.append("Both kittens wear tiny knit beanies.")
    if "迷你棒球帽" in prompt_zh:
        hints.append("Both kittens wear tiny baseball caps.")
    if "迷你芭蕾裙" in prompt_zh:
        hints.append("The white kitten wears a mini ballet tutu.")
    if "领结" in prompt_zh:
        hints.append("Both kittens wear tiny bow-tie ribbons.")
    return " ".join(hints)

def main():
    with open(RAW,"r",encoding="utf-8") as f:
        raw = json.load(f)
    dance = raw["mini_pet_dance"]

    # Determine action segments by iterating and checking action_zh from name
    prompts = []
    slug_seen = set()
    for i, item in enumerate(dance):
        num = item["序号"]
        name_zh = item["名称"]
        prompt_zh = item["完整提示词"]
        action_zh, _, _ = parse_name(name_zh)
        mood_zh = find_mood(prompt_zh)
        action_key = action_zh
        if action_key not in ACTIONS_EN:
            # fallback map
            for k in ACTIONS_EN:
                if k in action_zh:
                    action_key = k; break

        styling = styling_from_zh(prompt_zh)
        prompt_en = build_prompt_en(action_key, mood_zh, styling)
        title_en = build_title(action_key, mood_zh, num)

        # slug
        base_slug = slugify(title_en.lower()
                            .replace("—", "")
                            .replace("–", "")
                            .replace(",", "")
                            .replace(".", "")
                            .replace("'", "")
                            .replace(":", "")
                            .replace("&", "and")
                            .replace(" ", "-"))
        base_slug = re.sub(r"-+", "-", base_slug).strip("-")
        # ensure unique
        slug = base_slug
        n = 2
        while slug in slug_seen:
            slug = f"{base_slug}-{n}"; n += 1
        slug_seen.add(slug)

        # tags
        tag_action = ACTIONS_EN[action_key]["kw"]
        tag_mood = {
            "气氛轻松愉快": "playful",
            "萌到犯规": "ultra-cute",
            "充满活力的欢乐感": "high-energy",
            "治愈系": "healing",
            "带点小调皮": "mischievous",
            "甜蜜温馨": "sweet",
            "元气满满": "genki",
            "有点酷酷的": "cool",
            "像偶像练习生第一天": "trainee-debut",
            "路人偶然拍到的惊喜": "passerby-cam",
        }[mood_zh]
        tags = ["mini-kitten", "vertical-9-16", "cinematic", tag_action.replace(" ","-"), tag_mood, "10s-video"]

        prompts.append({
            "slug": slug,
            "title_en": title_en,
            "title_zh": name_zh.split("·")[0].strip() + " · " + name_zh.split("·")[2].strip() if "·" in name_zh else name_zh,
            "category": "video",
            "sub_category": "mini-pet-dance",
            "prompt_en": prompt_en,
            "prompt_zh": prompt_zh,
            "compatible_tools": ["sora","veo-3","kling","jimeng","pixverse","hailuo"],
            "aspect_ratio": "9:16",
            "duration": "10s",
            "difficulty": "intermediate",
            "tags": tags,
            "preview_urls": [],
            "version": "1.0",
            "last_updated": "2026-07-18"
        })
    return prompts

if __name__ == "__main__":
    prompts = main()
    with open("/app/data/所有对话/主对话/海外AI提示词站/_dance_en.json","w",encoding="utf-8") as f:
        json.dump(prompts, f, ensure_ascii=False, indent=2)
    print("wrote", len(prompts), "dance prompts")
    # quick self-check unique slugs
    slugs = [p["slug"] for p in prompts]
    print("unique?", len(set(slugs))==len(slugs))
    print("example slug:", prompts[0]["slug"])
