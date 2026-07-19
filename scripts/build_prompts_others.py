"""Translate 50 palm_mini_baby + 30 natural_disaster + 20 pet_shortdrama prompts.
Each entry is hand-crafted English; module returns full 100 prompt JSON."""
import json, re

# ===== palm_mini_baby: list of dicts with title_en, prompt_en, sub_category, tags =====
PALM_MINI_BABY = [
    # 1
    {"title_en":"Miniature Baby Shower Under a Palm-Sized Sprinkler",
     "prompt_en":"[Scene] Bathroom under a tiny shower head. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm, tilting its head up to look at the shower head above. [Shot] Overhead close-up: shower droplets rain down on the baby, who tilts back and opens its mouth to catch water with a joyful expression. [Style] Hyper-realistic miniature style, water-droplet SFX, vertical 9:16. [Audio] Flowing water plus cheerful BGM.",
     "tags":["bath-time","miniature-baby","water-fx","vertical-9-16","hyperreal"]},
    # 2
    {"title_en":"Miniature Baby Wrapped Like a Spring Roll in a Towel",
     "prompt_en":"[Scene] Bathroom vanity counter. [Characters] An ultra-tiny baby is snugly wrapped in a small white towel like a spring roll, only its round face poking out. [Shot] Close-up: adult hands cradle the towel-wrapped baby while the baby blinks its huge eyes. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Warm heartwarming BGM.",
     "tags":["bath-time","towel-wrap","miniature-baby","cozy","vertical-9-16"]},
    # 3
    {"title_en":"Finger Rubbing Miniature Baby's Back Blissfully",
     "prompt_en":"[Scene] Bathroom with warm lighting. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm while a fingertip gently rubs its back. [Shot] Side close-up: the finger scrubs, the baby narrows its eyes in blissful comfort. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Light warm BGM.",
     "tags":["bath-time","asmr-cute","finger-rub","miniature-baby","vertical-9-16"]},
    # 4
    {"title_en":"Miniature Baby Sipping From a Tiny Milk Bottle",
     "prompt_en":"[Scene] Living-room sofa, soft lighting. [Characters] An ultra-tiny baby in a light-blue onesie stands on an adult palm hugging a mini milk bottle with both arms. [Shot] Close-up: the baby stands on the palm hugging the bottle, gulping happily with eyes closed. [Style] Hyper-realistic miniature style, soft-focus background, vertical 9:16. [Audio] Suckling sounds plus warm BGM.",
     "tags":["feeding","milk-bottle","miniature-baby","cozy","vertical-9-16"]},
    # 5
    {"title_en":"Miniature Baby Covered in Carrot Puree — Innocent Face",
     "prompt_en":"[Scene] Beside a dining table in natural daylight. [Characters] An ultra-tiny baby in a bib stands on an adult palm, its face smeared with orange carrot puree. [Shot] Frontal close-up: the baby is covered in baby-food goo and blinks innocently at camera. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Comedic BGM.",
     "tags":["feeding","messy-eating","funny","miniature-baby","vertical-9-16"]},
    # 6
    {"title_en":"Giant Spoon Approaches Miniature Baby's Open Mouth",
     "prompt_en":"[Scene] Dining table, warm light. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm with a baby spoon in front. [Shot] Close-up: a comparatively giant spoon moves toward the baby's mouth; the baby opens its mouth wide in anticipation. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Cute SFX plus chewing sounds.",
     "tags":["feeding","giant-spoon","miniature-baby","cute-sfx","vertical-9-16"]},
    # 7
    {"title_en":"Miniature Baby Pushes Away Bowl of Greens With Disgust",
     "prompt_en":"[Scene] Dining table. [Characters] An ultra-tiny baby in a bib stands on an adult palm, a tiny bowl of green vegetables in front. [Shot] Close-up: the baby pushes the bowl away with its hands and shakes its head, face wrinkled in disgust. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Comedic refusal SFX.",
     "tags":["feeding","picky-eater","funny","miniature-baby","vertical-9-16"]},
    # 8
    {"title_en":"Miniature Baby Nibbles a Chunk of Strawberry",
     "prompt_en":"[Scene] Kitchen counter, natural light. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm holding a chunk of strawberry in both hands. [Shot] Close-up: the baby cradles the strawberry, biting tiny mouthfuls, red juice smearing the corners of its mouth. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Cheerful BGM.",
     "tags":["feeding","strawberry","miniature-baby","cute","vertical-9-16"]},
    # 9
    {"title_en":"Caught Red-Handed — Miniature Baby Sneaking a Cookie",
     "prompt_en":"[Scene] On a coffee table. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm holding a mini cookie. [Shot] Medium shot: the baby sneakily grabs the cookie, then suddenly looks up, expression frozen, caught in the act. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Tense SFX turning to comedic sting.",
     "tags":["feeding","cookie-thief","funny","miniature-baby","vertical-9-16"]},
    # 10
    {"title_en":"Miniature Baby Drinks Juice Through a Mini Straw Cup",
     "prompt_en":"[Scene] Dining table with a colorful backdrop. [Characters] An ultra-tiny baby in a bib stands on an adult palm with a mini straw-cup in front. [Shot] Close-up: the baby bends over to drink from the straw; the straw is so long it nearly topples the baby forward. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Slurping sounds plus cute BGM.",
     "tags":["feeding","straw-cup","funny","miniature-baby","vertical-9-16"]},
    # 11
    {"title_en":"Miniature Baby Finishes Cake and Licks Cream-Covered Lips",
     "prompt_en":"[Scene] Birthday scene with colorful balloons in the background. [Characters] An ultra-tiny baby in a bib stands on an adult palm; a slice of cake sits in front. [Shot] Close-up: the baby finishes eating, face smeared with cream, contentedly licking its lips. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Birthday BGM shifting into comedic sting.",
     "tags":["feeding","birthday-cake","funny","miniature-baby","vertical-9-16"]},
    # 12
    {"title_en":"Miniature Baby Sees Broccoli — Face Scrunches in Disgust",
     "prompt_en":"[Scene] Dining table. [Characters] An ultra-tiny baby in a bib stands on an adult palm, a floret of broccoli in front. [Shot] Close-up: the baby sees the broccoli and squishes all facial features together in exaggerated disgust. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Comedic disgust SFX.",
     "tags":["feeding","broccoli-hate","funny","miniature-baby","vertical-9-16"]},
    # 13
    {"title_en":"Miniature Baby Hiccups and Startles Itself",
     "prompt_en":"[Scene] Beside a dining table. [Characters] An ultra-tiny baby in a bib stands on an adult palm, round belly puffed out. [Shot] Close-up: the baby hiccups, then freezes with an astonished expression at its own sound. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Hiccup SFX plus startled sting.",
     "tags":["feeding","hiccup","funny","miniature-baby","vertical-9-16"]},
    # 14
    {"title_en":"Miniature Baby Yawns Deeply on the Palm at Dawn",
     "prompt_en":"[Scene] Bedroom in soft morning light. [Characters] An ultra-tiny baby in white pajamas stands on an adult palm. [Shot] Close-up: the baby opens its mouth wide in a huge yawn, eyes squinting into slits, watery-eyed. [Style] Hyper-realistic miniature style, soft dawn color grade, vertical 9:16. [Audio] Yawn SFX plus morning BGM.",
     "tags":["sleep","yawn","cozy","miniature-baby","vertical-9-16"]},
    # 15
    {"title_en":"Miniature Baby Wrapped in a Tiny Blanket, Sleeping Soundly",
     "prompt_en":"[Scene] On the bed, soft lighting. [Characters] An ultra-tiny baby is wrapped in a mini blanket with only its round face poking out. [Shot] Top-down close-up: the baby is bundled up, eyes closed, expression peaceful. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Silent BGM plus faint snore.",
     "tags":["sleep","cozy","blanket-burrito","miniature-baby","vertical-9-16"]},
    # 16
    {"title_en":"Miniature Baby Just Woke Up — Bedhead and Confusion",
     "prompt_en":"[Scene] Bedroom, natural light. [Characters] An ultra-tiny baby in white pajamas stands on an adult palm with messy hair. [Shot] Frontal close-up: freshly woken baby looks around confused, hair sticking up. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Comedic dazed SFX.",
     "tags":["wake-up","bedhead","funny","miniature-baby","vertical-9-16"]},
    # 17
    {"title_en":"Miniature Baby Reaches for a Sky-High Morning Stretch",
     "prompt_en":"[Scene] Bedroom at dawn. [Characters] An ultra-tiny baby in white pajamas stands on an adult palm. [Shot] Medium shot: the baby raises both arms high in a big stretch, eyes closed in bliss. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Cheerful BGM.",
     "tags":["wake-up","stretch","cozy","miniature-baby","vertical-9-16"]},
    # 18
    {"title_en":"Miniature Baby Rubs Sleepy Eyes on Palm",
     "prompt_en":"[Scene] Bedroom with warm light. [Characters] An ultra-tiny baby in white pajamas stands on an adult palm. [Shot] Frontal close-up: the baby rubs its eyes with tiny hands, half-asleep. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Warm BGM.",
     "tags":["wake-up","eye-rub","cozy","miniature-baby","vertical-9-16"]},
    # 19
    {"title_en":"Miniature Baby Snoring With a Snot Bubble That Blows and Pops",
     "prompt_en":"[Scene] On the bed, soft light. [Characters] An ultra-tiny baby lies on a mini pillow, a snot bubble slowly inflating from its nose. [Shot] Overhead close-up: the bubble inflates and pops in a loop as the baby sleeps. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Snoring plus comedic BGM.",
     "tags":["sleep","snot-bubble","funny","miniature-baby","vertical-9-16"]},
    # 20
    {"title_en":"Miniature Baby Rolls in Sleep — Almost Falls Off the Palm",
     "prompt_en":"[Scene] Bedroom. [Characters] An ultra-tiny baby in pajamas lies asleep on an adult palm. [Shot] Side view: the baby rolls to the edge of the palm and stops just before falling. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Tense-to-relieved SFX.",
     "tags":["sleep","near-miss","funny","miniature-baby","vertical-9-16"]},
    # 21
    {"title_en":"Miniature Baby Falls Asleep Standing While Hugging Its Bottle",
     "prompt_en":"[Scene] On a sofa, soft light. [Characters] An ultra-tiny baby in pajamas stands on an adult palm, hugging a mini milk bottle. [Shot] Close-up: the baby dozes off while standing, head nodding forward. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Quiet lullaby.",
     "tags":["sleep","milk-bottle","cozy","miniature-baby","vertical-9-16"]},
    # 22
    {"title_en":"Mini Alarm Clock Wakes Miniature Baby — Grumpy Slap",
     "prompt_en":"[Scene] Bedside table at dawn. [Characters] An ultra-tiny baby in pajamas stands on an adult palm, a mini alarm clock in front. [Shot] Close-up: the clock rings, the baby angrily smacks it and rolls back to sleep. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Alarm ring plus grumpy SFX.",
     "tags":["wake-up","alarm-clock","funny","miniature-baby","vertical-9-16"]},
    # 23
    {"title_en":"Miniature Baby Naps Face-Down on Palm, Drooling",
     "prompt_en":"[Scene] Living room in afternoon sunlight. [Characters] An ultra-tiny baby in white clothes lies face-down on an adult palm napping. [Shot] Top-down: the baby drools from the corner of its mouth, tiny bottom sticking up. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Quiet warm BGM.",
     "tags":["sleep","face-down-nap","cozy","miniature-baby","vertical-9-16"]},
    # 24
    {"title_en":"White Bow Placed on Miniature Baby's Head — Instant Smile",
     "prompt_en":"[Scene] Living room, soft light. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm; a white bow is placed on its head. [Shot] Close-up: fingers place the bow, baby's expression turns from frowning to a bright laugh. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Cute BGM.",
     "tags":["dress-up","bow-ribbon","cute","miniature-baby","vertical-9-16"]},
    # 25
    {"title_en":"Miniature Baby in Sunglasses Strikes a Cool Pocket Pose",
     "prompt_en":"[Scene] Solid-color backdrop, spotlight. [Characters] An ultra-tiny baby in a mini suit stands on an adult palm wearing black shades. [Shot] Frontal medium shot: baby wears sunglasses, hands in pockets, cool expression. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Cool swagger BGM.",
     "tags":["dress-up","sunglasses","cool","miniature-baby","vertical-9-16"]},
    # 26
    {"title_en":"Mini Baseball Cap Placed On Miniature Baby — Head Tilts",
     "prompt_en":"[Scene] Bedroom, natural light. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm; a mini baseball cap is set on its head. [Shot] Close-up: the cap tilts, the baby tilts its head with the cap, adorable expression. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Light cheerful BGM.",
     "tags":["dress-up","baseball-cap","cute","miniature-baby","vertical-9-16"]},
    # 27
    {"title_en":"Miniature Baby in Denim Overalls, Smug Stance on Palm",
     "prompt_en":"[Scene] Solid-color backdrop. [Characters] An ultra-tiny baby in mini denim overalls stands on an adult palm. [Shot] Full-body close-up: baby tugs the overall straps proudly with a smug expression. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Country-style BGM.",
     "tags":["dress-up","denim-overalls","cute","miniature-baby","vertical-9-16"]},
    # 28
    {"title_en":"Miniature Baby in Red Scarf, Neck Snuggled Inside",
     "prompt_en":"[Scene] Snowy backdrop. [Characters] An ultra-tiny baby in a white sweater stands on an adult palm, a red mini scarf around its neck. [Shot] Close-up: the baby buries its neck into the scarf, only half its face visible. [Style] Hyper-realistic miniature style, snow scene, vertical 9:16. [Audio] Winter warm BGM.",
     "tags":["dress-up","scarf","winter","miniature-baby","vertical-9-16"]},
    # 29
    {"title_en":"Miniature Baby in a Mini Crown Plays Serious King",
     "prompt_en":"[Scene] Palace-style backdrop. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm wearing a gold mini crown. [Shot] Frontal close-up: baby wears the crown in mock-royal seriousness, then bursts into laughter. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Royal fanfare cutting to comedic sting.",
     "tags":["dress-up","crown","royal","miniature-baby","vertical-9-16"]},
    # 30
    {"title_en":"Miniature Baby Discovers Its Own Flowered Bib",
     "prompt_en":"[Scene] Beside a dining table. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm, a floral bib tied around its neck. [Shot] Close-up: the baby looks down at its bib, curiously touching it. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Cute BGM.",
     "tags":["dress-up","bib","curious","miniature-baby","vertical-9-16"]},
    # 31
    {"title_en":"Miniature Baby in a Yellow Raincoat Looks Up at Falling Rain",
     "prompt_en":"[Scene] Rainy backdrop. [Characters] An ultra-tiny baby in a mini yellow raincoat and boots stands on an adult palm. [Shot] Full-body close-up: baby in raincoat looks up at raindrops falling. [Style] Hyper-realistic miniature style, rain scene, vertical 9:16. [Audio] Rain sounds plus cheerful BGM.",
     "tags":["dress-up","raincoat","rainy","miniature-baby","vertical-9-16"]},
    # 32
    {"title_en":"Miniature Baby in Floral Crown Shyly Looks Down",
     "prompt_en":"[Scene] Garden backdrop. [Characters] An ultra-tiny baby in a white dress stands on an adult palm, a floral crown on its head. [Shot] Close-up: baby wears the crown, bashfully lowers head, fingers intertwined. [Style] Hyper-realistic miniature style, garden, vertical 9:16. [Audio] Pastoral BGM.",
     "tags":["dress-up","flower-crown","garden","miniature-baby","vertical-9-16"]},
    # 33
    {"title_en":"Miniature Baby in Red Superhero Cape Strikes a Heroic Pose",
     "prompt_en":"[Scene] Sky backdrop. [Characters] An ultra-tiny baby in a mini red cape stands on an adult palm. [Shot] Frontal medium: baby with cape, hands on hips, serious hero expression. [Style] Hyper-realistic miniature style, sky backdrop, vertical 9:16. [Audio] Heroic BGM.",
     "tags":["dress-up","superhero","heroic","miniature-baby","vertical-9-16"]},
    # 34
    {"title_en":"Miniature Baby Wails Big Fat Tears on Palm",
     "prompt_en":"[Scene] Living room in soft light. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Frontal close-up: mouth wide open crying, tears streaming down cheeks. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Baby crying plus tearjerker BGM.",
     "tags":["emotion","crying","sad","miniature-baby","vertical-9-16"]},
    # 35
    {"title_en":"Miniature Baby Giggles Uncontrollably on Palm",
     "prompt_en":"[Scene] Bright living room. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Frontal close-up: baby throws head back laughing, patting its tummy. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Baby laughter plus cheerful BGM.",
     "tags":["emotion","laughing","joyful","miniature-baby","vertical-9-16"]},
    # 36
    {"title_en":"Miniature Baby Pouts Angrily With Hands on Hips",
     "prompt_en":"[Scene] Solid-color backdrop. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Frontal medium: hands on hips, pouting furiously, eyebrows knit. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Comedic angry SFX.",
     "tags":["emotion","angry","funny","miniature-baby","vertical-9-16"]},
    # 37
    {"title_en":"Miniature Baby Gasps in Surprise on Palm",
     "prompt_en":"[Scene] Living room. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Frontal close-up: mouth suddenly drops open, eyes wide in shock. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Surprise sting.",
     "tags":["emotion","surprised","funny","miniature-baby","vertical-9-16"]},
    # 38
    {"title_en":"Miniature Baby Pouts With Watery Eyes — About to Cry",
     "prompt_en":"[Scene] Living room, soft light. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Frontal close-up: pouts, eyes redden, on the verge of tears. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Emotional sad BGM.",
     "tags":["emotion","about-to-cry","sad","miniature-baby","vertical-9-16"]},
    # 39
    {"title_en":"Miniature Baby Smirks With a Cocky Raised Brow",
     "prompt_en":"[Scene] Solid-color backdrop. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Frontal close-up: raises an eyebrow, smirks with an 'I'm the best' expression. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Smug BGM.",
     "tags":["emotion","smirk","cocky","miniature-baby","vertical-9-16"]},
    # 40
    {"title_en":"Miniature Baby So Sleepy It Rubs Both Eyes",
     "prompt_en":"[Scene] Bedroom with warm light. [Characters] An ultra-tiny baby in white pajamas stands on an adult palm. [Shot] Frontal close-up: eyes squinting to slits, rubbing them with tiny hands. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Quiet BGM.",
     "tags":["emotion","sleepy","cozy","miniature-baby","vertical-9-16"]},
    # 41
    {"title_en":"Miniature Baby Curls Up Scared in the Dark",
     "prompt_en":"[Scene] Dark backdrop. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Frontal close-up: baby shrinks arms and legs, hugging itself tightly in fear. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Tense BGM shifting to soothing.",
     "tags":["emotion","scared","cozy","miniature-baby","vertical-9-16"]},
    # 42
    {"title_en":"Miniature Baby Bounces With Excitement in Colorful Lights",
     "prompt_en":"[Scene] Living room with colorful lights. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Medium: baby bounces in place, waving arms with excited grin. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Upbeat BGM.",
     "tags":["emotion","excited","joyful","miniature-baby","vertical-9-16"]},
    # 43
    {"title_en":"Miniature Baby Zones Out With Blank Stare",
     "prompt_en":"[Scene] Living room, soft light. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Frontal close-up: blank eyes, mouth slightly open, spacing out. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Quiet comedic BGM.",
     "tags":["emotion","spaced-out","funny","miniature-baby","vertical-9-16"]},
    # 44
    {"title_en":"Miniature Baby Reaches for a Floating Red Balloon",
     "prompt_en":"[Scene] Living room, colorful balloons floating. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Medium: baby reaches for a floating red balloon, feet can't quite reach it. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Cheerful BGM.",
     "tags":["play","balloon","cute","miniature-baby","vertical-9-16"]},
    # 45
    {"title_en":"Miniature Baby Blows Soap Bubbles and Chases Them",
     "prompt_en":"[Scene] Sunny garden. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm holding a mini bubble wand. [Shot] Medium: baby blows a stream of bubbles and chases them, delighted. [Style] Hyper-realistic miniature style, garden, vertical 9:16. [Audio] Cheerful BGM plus bubble sounds.",
     "tags":["play","bubbles","joyful","miniature-baby","vertical-9-16"]},
    # 46
    {"title_en":"Miniature Baby Topples a Mini Block Tower",
     "prompt_en":"[Scene] On the floor. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm; colorful blocks stacked beside. [Shot] Top-down: baby pushes the block tower, blocks collapse. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Blocks tumble plus comedic BGM.",
     "tags":["play","blocks","funny","miniature-baby","vertical-9-16"]},
    # 47
    {"title_en":"Miniature Baby Chases a Fluttering Butterfly on Palm",
     "prompt_en":"[Scene] Flower-field garden. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Medium: a butterfly flies by, baby runs after it on the palm and nearly tumbles. [Style] Hyper-realistic miniature style, garden, vertical 9:16. [Audio] Pastoral BGM.",
     "tags":["play","butterfly","garden","miniature-baby","vertical-9-16"]},
    # 48
    {"title_en":"Miniature Baby Fires a Mini Water Gun and Gets Splashed",
     "prompt_en":"[Scene] Outdoor lawn. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm holding a mini water gun. [Shot] Side view: baby fires water, then gets splashed too, wide-eyed. [Style] Hyper-realistic miniature style, outdoors, vertical 9:16. [Audio] Water sounds plus comedic BGM.",
     "tags":["play","water-gun","funny","miniature-baby","vertical-9-16"]},
    # 49
    {"title_en":"Miniature Baby Attempts Somersault — Gets Stuck Halfway",
     "prompt_en":"[Scene] On a rug. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm. [Shot] Side: baby tries a somersault and gets stuck upside down, confused expression. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Comedic SFX.",
     "tags":["play","somersault","funny","miniature-baby","vertical-9-16"]},
    # 50
    {"title_en":"Miniature Baby Bounces a Mini Ball That Hits Its Head",
     "prompt_en":"[Scene] Living room. [Characters] An ultra-tiny baby in a white onesie stands on an adult palm with a mini ball in front. [Shot] Top-down: baby pats the ball, it bounces up and hits the baby's head. [Style] Hyper-realistic miniature style, vertical 9:16. [Audio] Bounce sound plus comedic BGM.",
     "tags":["play","ball","funny","miniature-baby","vertical-9-16"]},
]

# ===== natural_disaster (30) =====
DISASTER = [
    {"title_en":"Typhoon Makes Landfall — Colossal Waves Slam Coast",
     "prompt_en":"Ultra-wide aerial view, hyper-realistic cinematic quality, 8K, dim end-of-the-world lighting. A massive typhoon strikes a tropical coastline: a wall of ten-meter-tall dark blue waves rears up from the sea and crashes into a concrete seawall, exploding into thirty-meter-high sheets of white spray. Palm trees along the wall are bent nearly flat by hurricane-force winds; the sky churns with purple-black cumulonimbus and seabirds are swept up and vanish into the clouds. Slow-motion motion, camera dives from high aerial to face-on ocean level. Disaster-film style, 5 seconds.",
     "sub":"typhoon-coast","tags":["typhoon","tsunami","coast","disaster","cinematic-8k"]},
    {"title_en":"Massive Volcanic Eruption Splits the Night Sky",
     "prompt_en":"Low-angle wide shot, hyper-realistic cinematic 8K, deep-red-and-black palette. A massive stratovolcano erupts: a column of orange-red lava fountains three hundred meters into the sky while pyroclastic clouds tower kilometers high. Molten rocks arc through the sky trailing glowing tails, ash-fall darkens the atmosphere and shock rings ripple outward from the crater. Camera slowly cranes up from ground level to reveal the entire eruption column. Disaster-film style, 8 seconds.",
     "sub":"volcano-eruption","tags":["volcano","eruption","lava","disaster","cinematic-8k"]},
    {"title_en":"Magnitude 9 Earthquake Splits a City Street in Two",
     "prompt_en":"Street-level tracking shot, hyper-realistic 8K cinematic look, dusty overcast lighting. A magnitude-9 earthquake rips through downtown: a fissure two meters wide tears open along the middle of the street, asphalt buckling in waves; parked cars slide sideways and glass storefronts shatter in a chain reaction. Streetlights whip like reeds; power lines snap in showers of blue sparks. Handheld shake, camera dollies backward as the fissure races toward viewer. Disaster-film style, 6 seconds.",
     "sub":"earthquake-city","tags":["earthquake","urban","fissure","disaster","cinematic-8k"]},
    {"title_en":"Tsunami Wall Overwhelms a Coastal Village",
     "prompt_en":"Aerial wide shot, hyper-realistic 8K cinematic, grey stormy tones. A twenty-meter tsunami wall races toward a fishing village; the crest curls forward in slow motion, engulfing boats and rooftops as brown foam explodes. Debris — cars, timber, roofs — tumbles in the churning water. Camera pushes in from high above then descends parallel to the wave face. Disaster-film style, 8 seconds.",
     "sub":"tsunami","tags":["tsunami","coastal","flood","disaster","cinematic-8k"]},
    {"title_en":"Wildfire Sweeps Through a Redwood Forest",
     "prompt_en":"Low tracking shot, hyper-realistic 8K cinematic, hellish orange-red palette. A canopy-level wildfire roars through a redwood forest at high wind, embers streaming sideways, trees exploding into flame one after another. Deer and elk sprint across the frame silhouetted against the fire wall. Smoke plumes rise into a copper sky. Camera dollies laterally alongside the burn front. Disaster-film style, 6 seconds.",
     "sub":"wildfire","tags":["wildfire","forest","fire","disaster","cinematic-8k"]},
    {"title_en":"Category-5 Tornado Tears Through a Wheat Field",
     "prompt_en":"Wide side-on tracking shot, hyper-realistic 8K cinematic, apocalyptic grey-green tone. A category-5 tornado, its funnel over eight hundred meters wide, tears across a golden wheat field. Farmhouses shatter into wooden splinters that spiral upward; a red pickup truck is lifted twenty meters into the air. Debris rain streaks across the sky. Camera pans slowly to follow the funnel. Disaster-film style, 8 seconds.",
     "sub":"tornado","tags":["tornado","plains","destruction","disaster","cinematic-8k"]},
    {"title_en":"Ice Shelf Collapses Into the Southern Ocean",
     "prompt_en":"Aerial wide shot, hyper-realistic 8K cinematic, cold cyan palette. A hundred-meter-thick ice shelf calves off into the ocean: a section a kilometer long shears away, tumbling downward in slow motion, throwing up a curtain of green-white water three hundred meters high. Fractal cracks propagate across the surviving shelf. Camera drone circles slowly around the collapse. Disaster-film style, 8 seconds.",
     "sub":"ice-shelf","tags":["climate","antarctic","ice","disaster","cinematic-8k"]},
    {"title_en":"Sandstorm Wall Engulfs a Desert City",
     "prompt_en":"Ultra-wide aerial view, hyper-realistic cinematic 8K, ochre-orange palette. A five-hundred-meter-tall wall of sand rolls toward a modern desert city, swallowing skyscrapers one by one. Cars on the highway race away as visibility collapses to zero behind them. Camera slowly pushes forward at cloud height. Disaster-film style, 6 seconds.",
     "sub":"sandstorm","tags":["sandstorm","desert","urban","disaster","cinematic-8k"]},
    {"title_en":"Massive Flood Bursts Through a Dam",
     "prompt_en":"High-angle wide shot, hyper-realistic 8K cinematic, muted stormy palette. A concrete dam fails: a hundred-meter section explodes outward and a curtain of brown flood water crashes into the valley below, sweeping cars and houses like toys. Spray fills the air; debris churns in the surge. Camera dollies inward along the collapsing section. Disaster-film style, 8 seconds.",
     "sub":"dam-break","tags":["flood","dam","valley","disaster","cinematic-8k"]},
    {"title_en":"Meteor Streaks Across the Sky Before Impact",
     "prompt_en":"Ultra-wide sky shot, hyper-realistic 8K cinematic, deep purple night palette. A car-sized meteor streaks across the atmosphere trailing a brilliant white-blue plasma tail, city skyline silhouetted below. Sonic-boom shockwaves ripple across cloud layers; onlookers point upward in awe. Camera slowly tracks across the sky. Disaster sci-fi style, 5 seconds.",
     "sub":"meteor","tags":["meteor","sky","sci-fi","disaster","cinematic-8k"]},
    {"title_en":"Blizzard Buries a Mountain Town Overnight",
     "prompt_en":"Aerial night view, hyper-realistic 8K cinematic, cold blue palette. A super-blizzard buries a mountain town: horizontal snow streaks the sky, buildings shrink under three-meter drifts, only chimneys and antenna tips visible. A single lamp glows through the storm. Camera slowly cranes downward through the snow. Disaster-film style, 6 seconds.",
     "sub":"blizzard","tags":["blizzard","winter","mountain","disaster","cinematic-8k"]},
    {"title_en":"Landslide Consumes a Cliffside Village",
     "prompt_en":"Wide side shot, hyper-realistic 8K cinematic, muddy brown tone. A saturated cliffside collapses after days of rain: earth, boulders, and pine trees slide down in a slow-motion avalanche, engulfing a stone-built village at the base. Dust bloom rises into the valley. Camera pans horizontally. Disaster-film style, 6 seconds.",
     "sub":"landslide","tags":["landslide","cliff","rain","disaster","cinematic-8k"]},
    {"title_en":"Solar Flare Erupts From the Sun's Surface",
     "prompt_en":"Extreme close-up on the Sun, hyper-realistic 8K cinematic, molten orange palette. A colossal solar flare erupts, twisting streamers of plasma arc thousands of kilometers into space, magnetic loops shimmer across the surface. Frame slowly zooms out to reveal Earth-sized proportions. Disaster sci-fi style, 5 seconds.",
     "sub":"solar-flare","tags":["solar-flare","space","sun","sci-fi","cinematic-8k"]},
    {"title_en":"Ashfall From Erupting Volcano Blackens the Sky",
     "prompt_en":"Wide low-angle shot, hyper-realistic 8K cinematic, ashen grey palette. A distant volcano continues to erupt while heavy ashfall blankets a small city in real time: rooftops turn grey, cars covered, panicked pedestrians shield faces with cloth. Ash flakes drift like macabre snowflakes. Camera pushes in slowly. Disaster-film style, 6 seconds.",
     "sub":"ashfall","tags":["ashfall","volcano","city","disaster","cinematic-8k"]},
    {"title_en":"Massive Sinkhole Swallows an Intersection",
     "prompt_en":"Overhead drone shot, hyper-realistic 8K cinematic, urban daylight palette. A sudden circular sinkhole opens beneath a busy intersection, swallowing cars, traffic lights and a chunk of the sidewalk in seconds. Water gushes from severed mains. Camera slowly descends into the pit. Disaster-film style, 5 seconds.",
     "sub":"sinkhole","tags":["sinkhole","urban","disaster","cinematic-8k","aerial"]},
    {"title_en":"Giant Lightning Bolt Strikes a Skyscraper",
     "prompt_en":"Low-angle upward shot, hyper-realistic 8K cinematic, deep blue-purple night palette. A branching purple-white megabolt of lightning descends from storm clouds and strikes the antenna of a sixty-story glass skyscraper; orange sparks shower from the lightning rod as the entire tower is illuminated, the branching arc reflecting across the facade. Extreme slow motion, camera cranes from street to rooftop. Disaster sci-fi style, 5 seconds.",
     "sub":"lightning-skyscraper","tags":["lightning","storm","skyscraper","sci-fi","cinematic-8k"]},
    {"title_en":"Acid Rain Downpour Etches a Steel Bridge",
     "prompt_en":"Medium wide shot, hyper-realistic 8K cinematic, sickly green-yellow palette. Corrosive acid rain pours down on a steel truss bridge; the paint bubbles and peels, rust blooms on the beams, and toxic mist rises from puddles. A single figure in a hazmat suit runs across. Camera dollies along the bridge deck. Disaster sci-fi style, 6 seconds.",
     "sub":"acid-rain","tags":["acid-rain","bridge","toxic","sci-fi","cinematic-8k"]},
    {"title_en":"Massive Hail Storm Shatters Car Roofs",
     "prompt_en":"Overhead wide shot, hyper-realistic 8K cinematic, grey stormy palette. Baseball-sized hailstones hammer a parking lot, denting car roofs, shattering windshields, ricocheting off asphalt in slow motion. Trees strip of leaves under the impact. Camera pushes in slowly. Disaster-film style, 5 seconds.",
     "sub":"hailstorm","tags":["hail","storm","cars","disaster","cinematic-8k"]},
    {"title_en":"Ice Storm Encases an Entire Forest in Glass",
     "prompt_en":"Aerial slow tracking shot, hyper-realistic 8K cinematic, silver-white palette. An ice storm coats every branch in a thick shell of clear ice; entire pine forests bend under the weight, branches snapping under sunlight glinting off the ice. Camera drone glides sideways above the canopy. Disaster-film style, 6 seconds.",
     "sub":"ice-storm","tags":["ice-storm","forest","winter","disaster","cinematic-8k"]},
    {"title_en":"Underwater Earthquake Cracks the Sea Floor",
     "prompt_en":"Underwater wide shot, hyper-realistic 8K cinematic, deep-blue palette lit by silt clouds. A magnitude-9 seaquake tears an eight-hundred-meter fissure across the abyssal floor; sediment plumes billow upward, hydrothermal jets shoot glowing water and shockwaves distort the water column. Bioluminescent creatures scatter. Camera pans slowly along the fissure. Disaster sci-fi style, 8 seconds.",
     "sub":"seaquake","tags":["seaquake","underwater","abyss","sci-fi","cinematic-8k"]},
    {"title_en":"Massive Waterspout Rises Over Open Ocean",
     "prompt_en":"Aerial wide shot, hyper-realistic 8K cinematic, storm blue-grey palette. A colossal waterspout, four hundred meters tall, connects the ocean surface to a rotating supercell cloud, water spiraling upward in a translucent funnel. Nearby yachts race away. Camera drone circles slowly. Disaster-film style, 6 seconds.",
     "sub":"waterspout","tags":["waterspout","ocean","storm","disaster","cinematic-8k"]},
    {"title_en":"Massive Avalanche Buries an Alpine Village",
     "prompt_en":"High-angle wide shot, hyper-realistic 8K cinematic, cool blue-white palette. A wall of snow, twenty meters high, roars down an Alpine slope, engulfing chalets and pine trees; a plume of powder billows fifty meters into the air. Camera pans horizontally to follow the leading edge. Disaster-film style, 8 seconds.",
     "sub":"avalanche","tags":["avalanche","alpine","snow","disaster","cinematic-8k"]},
    {"title_en":"Aurora Storm Wraps the Poles in Blood-Red Curtains",
     "prompt_en":"Wide sky shot, hyper-realistic 8K cinematic, deep violet palette. A geomagnetic superstorm floods the polar sky with pulsating red and green auroral curtains that ripple like liquid, satellites arc as bright dots overhead. A lone research base glows below. Camera slowly cranes upward. Disaster sci-fi style, 6 seconds.",
     "sub":"aurora-storm","tags":["aurora","geomagnetic","polar","sci-fi","cinematic-8k"]},
    {"title_en":"Locust Swarm Blackens the Sky Above a Wheat Field",
     "prompt_en":"Wide low-angle shot, hyper-realistic 8K cinematic, dusty yellow palette. A biblical locust swarm, kilometers wide, sweeps across a wheat field, darkening the sky to twilight. Farmers wave helplessly; the crop is stripped in seconds behind the leading edge. Camera dollies inward through the swarm. Disaster-film style, 6 seconds.",
     "sub":"locust-swarm","tags":["locust","swarm","agriculture","disaster","cinematic-8k"]},
    {"title_en":"Comet Fragment Splashes Down in the Pacific",
     "prompt_en":"Ultra-wide aerial shot, hyper-realistic 8K cinematic, brilliant flash palette. A comet fragment two hundred meters wide slams into the Pacific Ocean at forty kilometers per second, throwing a mushroom-shaped column of steam and water three kilometers high; a ring-wave races outward. Camera at 20 km altitude, slow orbit. Disaster sci-fi style, 8 seconds.",
     "sub":"comet-impact","tags":["comet","impact","ocean","sci-fi","cinematic-8k"]},
    {"title_en":"Two Tornadoes Dance Side by Side Across the Plains",
     "prompt_en":"Aerial side shot, hyper-realistic 8K cinematic, apocalyptic lead-grey palette. Two colossal black tornadoes tear across the Kansas plains eight hundred meters apart, forming a low-pressure vacuum between them that sucks field crops sideways; the storm sky is stretched between the two vortices. Slow lateral pan. Disaster-epic style, 10 seconds.",
     "sub":"twin-tornadoes","tags":["tornado","twin","plains","disaster","cinematic-8k"]},
    {"title_en":"Sudden Blizzard Whiteout on a Mountain Highway",
     "prompt_en":"Wide highway shot, hyper-realistic 8K cinematic, ghost-white palette. A whiteout blizzard descends on a mountain highway in seconds; visibility drops to five meters, semi-trucks slide sideways, hazard lights blur into halos. Camera tracks alongside a jackknifing trailer. Disaster-film style, 6 seconds.",
     "sub":"whiteout","tags":["whiteout","blizzard","highway","disaster","cinematic-8k"]},
    {"title_en":"Coastal Cliff Crumbles Into the Sea",
     "prompt_en":"Aerial oblique shot, hyper-realistic 8K cinematic, moody blue-grey palette. A hundred-meter chalk cliff shears off and tumbles into the sea, throwing up a curtain of chalky spray; seagulls scatter from the cliff face. Camera drone slowly retreats. Disaster-film style, 5 seconds.",
     "sub":"cliff-collapse","tags":["cliff","erosion","coast","disaster","cinematic-8k"]},
    {"title_en":"Massive Sand Dune Avalanche Buries a Caravan",
     "prompt_en":"Wide side shot, hyper-realistic 8K cinematic, burning orange desert palette. A 300-meter dune destabilizes and its face slides down, engulfing a camel caravan at the base in a slow-motion torrent of sand; a dust plume erupts upward. Camera pans slowly. Disaster-film style, 6 seconds.",
     "sub":"dune-avalanche","tags":["dune","desert","caravan","disaster","cinematic-8k"]},
    {"title_en":"Massive EF-5 Tornado Approaches a Suburban Street",
     "prompt_en":"Street-level wide shot, hyper-realistic 8K cinematic, greenish storm palette. An EF-5 tornado, its funnel a kilometer wide, chews toward a suburban cul-de-sac at 80 km/h; roofs peel off, cars roll end-over-end, power poles snap. A dog runs across the empty street. Camera stays static. Disaster-film style, 8 seconds.",
     "sub":"suburban-tornado","tags":["tornado","suburb","destruction","disaster","cinematic-8k"]},
]

# ===== pet_shortdrama (20) =====
DRAMA = [
    {"title_en":"Office Blame Shift — Husky Boss vs Golden Retriever Newbie",
     "sub":"pet-short-drama-office-blame",
     "prompt_en":"[Scene] Open-plan office at 10 a.m., cool fluorescent light, cubicle walls plastered with sticky notes, dual monitors on desks, coffee machine steaming.\n[Characters] Lead A: Husky veteran, grey polo with lanyard ID, hands on hips, glaring; Lead B: Golden Retriever newcomer, light-blue shirt with ponytail, clutching laptop nervously.\n[Shot 1 / 0-7s] Medium eye-level dolly pushing into the Husky's close-up. Husky points a paw at the Golden Retriever and announces to the whole office: \"This PPT deck got broken by little Zhang last night — the client just rejected it and it's all her fault!\"\n[Shot 2 / 7-14s] Reverse close-up on the Golden Retriever opening her laptop, pulling back to wide. She calmly reveals a DingTalk chat screenshot on screen and counters: \"Wang, you sent me your final version at 10 p.m. last night — check the receipt timestamp. I never touched it.\"\n[Style] Hyperrealistic anthropomorphic style, cold office-drama lighting, screen glare on monitors.\n[Audio] Husky: middle-aged male voice, sinister; newcomer: young female voice, resolute; BGM: tense drum-hits cutting to silence; SFX: rapid keyboard clacking, screen unlock chime, low office hum.",
     "duration":"14s","aspect":"16:9",
     "tags":["office-drama","husky","golden-retriever","blame-shift","dialogue"]},
    {"title_en":"Colleague Won't Return the Loan — Parking-Lot Showdown",
     "sub":"pet-short-drama-loan-parking-lot",
     "prompt_en":"[Scene] Company parking lot at 6 p.m., orange sunset, painted parking lines, a few cars around; a tabby-cat's car is up front while an orange cat approaches from the distance.\n[Characters] Lead A: Tabby cat in a black suit with car keys, hands on hips beside his car; Lead B: Orange cat in a wrinkled hoodie with backpack, pretending to scroll his phone to detour around.\n[Shot 1 / 0-7s] Medium tracking shot follows the orange cat dodging the tabby, cutting to a close-up as the tabby blocks his path. The tabby steps forward, extends a paw, and demands: \"You borrowed 5000 last month. You've been avoiding me for three months. We settle this today.\"\n[Shot 2 / 7-14s] Reverse close-up on the orange cat yanking his suit lapel, pulling back to wide. The orange cat pulls a receipt from his backpack and hands it back, righteous: \"I transferred it last week, you said you got it. Want to check the record? You forgot.\"\n[Style] Hyperrealistic anthropomorphic style, sunset-warm parking-lot atmosphere, empty lot depth.\n[Audio] Tabby: stern debt-collector male voice; orange cat: assertive male voice; BGM: tense drum-hits shifting to awkward slow tempo; SFX: footsteps, receipt tearing, phone swipe.",
     "duration":"14s","aspect":"16:9",
     "tags":["office-drama","cats","debt","confrontation","dialogue"]},
    {"title_en":"Sugar Mama Contract — Persian Elite vs Innocent Kitten",
     "sub":"pet-short-drama-sugar-mama",
     "prompt_en":"[Scene] Penthouse living room at 2 p.m., floor-to-ceiling window light, abstract oil painting on the wall, white sheep-wool throw on the couch, luxury watch and black credit card on the table, Persian-pattern rug.\n[Characters] Lead A: Elderly Persian sugar mama, gold silk robe with diamond necklace, gold-rimmed glasses, hands on hips; Lead B: Baby-faced kitten-puppy hybrid, light-blue tee and shorts, cradling the luxury watch curiously.\n[Shot 1 / 0-7s] Medium couch shot pushing into the Persian's close-up. She slaps the black card onto the table with a paw and, with a lazy raised brow, sets her terms: \"Swipe this card freely. But tonight you come to the opera with me — no phone, no eyes on anyone else.\"\n[Shot 2 / 7-14s] Reverse close-up on the innocent-faced kitten, pulling to wide with the Persian face-palming. The kitten naively holds up the black card and asks; the Persian instantly face-palms: \"Sis, can this card cover my mom's hospital bill? She needs 100k. I'll accompany you for three months.\"\n[Style] Hyperrealistic anthropomorphic style, luxury penthouse warm-gold tone, highlights on watch and card.\n[Audio] Sugar mama: middle-aged female voice, lazy sultry; kitten: young male voice, naive; BGM: jazz saxophone shifting to awkward piano; SFX: card slap on table, silk rustle, deep inhale.",
     "duration":"14s","aspect":"16:9",
     "tags":["romance-drama","persian-cat","sugar-mama","satire","dialogue"]},
    {"title_en":"Landlord vs Tenant — Rent Hike Standoff",
     "sub":"pet-short-drama-rent-hike",
     "prompt_en":"[Scene] Old apartment corridor at 8 p.m., yellow ceiling light, peeling wallpaper, red metal door with 'FU' character, mops leaning outside.\n[Characters] Lead A: Landlord Shar-Pei in a wife-beater with cigarette behind ear, wrinkled brow, key ring in paw; Lead B: Tenant Border Collie in office shirt, briefcase, exhausted after work.\n[Shot 1 / 0-7s] Medium at door, pushing into Shar-Pei's close-up. Landlord flicks his cigarette ash, smirks and drops the news: \"Starting next month rent is up 800 — market rate, take it or leave it, plenty of others waiting.\"\n[Shot 2 / 7-14s] Reverse close-up on the Border Collie unlocking his phone, pulling to wide. Collie shows a chat screenshot: \"Uncle Wang next door pays 300 less than me — same layout. Are we still doing this?\"\n[Style] Hyperrealistic anthropomorphic style, corridor tungsten light, cigarette smoke haze.\n[Audio] Shar-Pei: gravelly middle-aged male; Collie: composed young male; BGM: tense low bass; SFX: keys jingling, cigarette exhale, phone tap.",
     "duration":"14s","aspect":"16:9",
     "tags":["life-drama","landlord","rent","standoff","dialogue"]},
    {"title_en":"Boyfriend Caught Texting Ex — Café Confrontation",
     "sub":"pet-short-drama-caught-texting",
     "prompt_en":"[Scene] Bright café at 3 p.m., large windows with soft daylight, latte-art cups on the marble table, potted monstera in the corner.\n[Characters] Lead A: Girlfriend Poodle in a beige knit dress, arms folded, glare piercing; Lead B: Boyfriend Corgi in flannel, phone in paw hidden under table, guilty smile.\n[Shot 1 / 0-7s] Medium two-shot pushing into the Poodle's close-up. She snatches the phone off the table and shows the screen to camera: \"Xiao Yu texts you at 11 p.m. every night? And you reply within a minute? Explain.\"\n[Shot 2 / 7-14s] Reverse close-up on the Corgi stammering, pulling to wide. Corgi stutters an excuse; Poodle stands, drops a coin on the table and walks out: \"Save it. Our story ends here.\"\n[Style] Hyperrealistic anthropomorphic style, warm café daylight, shallow depth of field.\n[Audio] Poodle: sharp female voice; Corgi: nervous male voice; BGM: quiet piano building tension; SFX: phone slam on marble, coin drop, chair scrape.",
     "duration":"14s","aspect":"16:9",
     "tags":["romance-drama","poodle","corgi","betrayal","dialogue"]},
    {"title_en":"In-Laws Meet the Fiancé — Awkward Dinner",
     "sub":"pet-short-drama-in-laws-dinner",
     "prompt_en":"[Scene] Traditional dining room at 7 p.m., warm chandelier, round table full of steaming dishes, red tablecloth, framed calligraphy on wall.\n[Characters] Lead A: Bride's father, stern Doberman in white shirt, arms crossed; Lead B: Fiancé Chihuahua in oversized suit, nervous shivers, red-face; supporting: Bride Papillon in floral dress with anxious smile.\n[Shot 1 / 0-7s] Medium dinner shot pushing into Doberman's close-up. Father grunts, taps chopsticks on rim of bowl, and grills: \"Salary? House? Car? Any of the three, or all of the three?\"\n[Shot 2 / 7-14s] Reverse close-up on the Chihuahua sweating, pull to wide. Fiancé stands up, takes a shaky breath, replies: \"Uncle, I have none of the three now — but I have a plan, and I have your daughter's back for life.\"\n[Style] Hyperrealistic anthropomorphic style, warm family-dinner light, glossy dish highlights.\n[Audio] Doberman: deep authoritative male; Chihuahua: young male, cracking voice; BGM: awkward quiet strings; SFX: chopstick tap, water sip, silent room.",
     "duration":"14s","aspect":"16:9",
     "tags":["family-drama","doberman","chihuahua","in-laws","dialogue"]},
    {"title_en":"Startup Founder Fires an Old Friend",
     "sub":"pet-short-drama-fire-friend",
     "prompt_en":"[Scene] Small startup office at 9 p.m., cool ceiling light, exposed brick wall, whiteboards full of KPIs, empty coffee cups.\n[Characters] Lead A: Founder Bulldog in hoodie with lanyard, dark circles, sitting behind laptop; Lead B: Old friend cofounder Beagle in polo, arms folded, betrayed look.\n[Shot 1 / 0-7s] Medium office shot pushing into Bulldog's close-up. Founder slides an envelope across the desk and quietly says: \"You've missed OKRs three quarters running. As friends we'll always be — but not as coworkers. This is your severance.\"\n[Shot 2 / 7-14s] Reverse close-up on Beagle sliding the envelope back, pulling to wide. Beagle stands, retorts: \"You forgot who wrote the first line of code with you at 3 a.m. Keep the money. I'll leave you the company.\"\n[Style] Hyperrealistic anthropomorphic style, late-night office cool tone, screen glow on faces.\n[Audio] Bulldog: firm mature male; Beagle: emotional male; BGM: melancholic piano; SFX: envelope slide, chair scrape, keyboard.",
     "duration":"14s","aspect":"16:9",
     "tags":["office-drama","startup","friendship","firing","dialogue"]},
    {"title_en":"Neighbor Complains About Loud Piano Practice",
     "sub":"pet-short-drama-loud-piano",
     "prompt_en":"[Scene] Apartment door at 10 p.m., dim hallway light, welcome mat, red 'quiet please' notice taped to wall.\n[Characters] Lead A: Angry neighbor Bulldog in bathrobe with sleeping cap, red-eyed; Lead B: Music-student Siberian Cat in white sweater and hairband, holding sheet music, apologetic.\n[Shot 1 / 0-7s] Medium doorway shot pushing into Bulldog's close-up. Neighbor pounds the door, then vents: \"Every night 9 to 12, Chopin no. 12 on repeat! My kid has exams and my wife is pregnant. Enough!\"\n[Shot 2 / 7-14s] Reverse close-up on the Siberian Cat handing over headphones, pull to wide. Cat bows apologetically: \"Sorry. Here's a wireless piano headphone — I'll practice silent from now on. Thank you for being patient.\"\n[Style] Hyperrealistic anthropomorphic style, hallway warm night lamp, subtle shadows.\n[Audio] Bulldog: booming middle-aged male; Cat: soft young female; BGM: piano fading to silence; SFX: knock, door creak, sheet music rustle.",
     "duration":"14s","aspect":"16:9",
     "tags":["life-drama","neighbor","noise","apology","dialogue"]},
    {"title_en":"Rich Kid Bullied by New Classmates on First Day",
     "sub":"pet-short-drama-bullied-first-day",
     "prompt_en":"[Scene] Middle-school hallway at 12 p.m., daylight through windows, blue lockers, poster of exam schedule.\n[Characters] Lead A: Rich transfer student Samoyed in immaculate uniform with brand-new backpack, quiet demeanor; Lead B: Bully leader Bull Terrier with backwards cap, two Pug lackeys smirking.\n[Shot 1 / 0-7s] Medium hallway shot pushing into Bull Terrier's close-up. Bully knocks the Samoyed's backpack off, laughs: \"Pretty bag, princess. This is our floor — pay a toll or turn back.\"\n[Shot 2 / 7-14s] Reverse close-up on the Samoyed picking up the bag, pull to wide. Samoyed calmly stands, delivers a call to the phone: \"Dad, please tell Principal Ma to check hallway camera 3. That will settle it.\" The Bull Terrier's smile freezes.\n[Style] Hyperrealistic anthropomorphic style, corridor daylight, locker reflection.\n[Audio] Bully: cocky teen male; Samoyed: calm teen male; BGM: tense electronic; SFX: backpack drop, phone ring.",
     "duration":"14s","aspect":"16:9",
     "tags":["school-drama","bully","confrontation","samoyed","dialogue"]},
    {"title_en":"Cheating Husband Meets Wife's Lawyer",
     "sub":"pet-short-drama-cheating-husband",
     "prompt_en":"[Scene] Divorce lawyer's office at 11 a.m., bright glass walls, minimalist desk with laptop, city view behind.\n[Characters] Lead A: Cheating husband Dalmatian in wrinkled suit, wedding ring, sweating; Lead B: Wife's Lawyer Border Collie in tailored blazer, glasses, folder in paw; supporting: Wife Poodle sitting silently in the corner.\n[Shot 1 / 0-7s] Medium office pushing into Border Collie's close-up. Lawyer opens folder and slides photos across: \"Room 802 of the Hilton, Tuesday, Thursday, and Saturday nights for three weeks. Our terms are non-negotiable.\"\n[Shot 2 / 7-14s] Reverse close-up on Dalmatian's trembling paws, pull to wide. Dalmatian looks to his wife, croaks: \"Give me one chance. I'll give up everything.\" Poodle turns her head away without a word.\n[Style] Hyperrealistic anthropomorphic style, cool office light, evidence photo highlights.\n[Audio] Lawyer: cold sharp female; husband: broken male; BGM: cold ambient pad; SFX: photo slap on desk, chair squeak.",
     "duration":"14s","aspect":"16:9",
     "tags":["romance-drama","divorce","betrayal","lawyer","dialogue"]},
    {"title_en":"Best Friend Reveals Long-Hidden Feelings",
     "sub":"pet-short-drama-friend-confession",
     "prompt_en":"[Scene] University rooftop at 8 p.m., city lights below, fairy lights around edge, two cans of beer on the ledge.\n[Characters] Lead A: Female friend Shiba Inu in oversized hoodie, hair down, nervous grip on beer; Lead B: Male friend Border Collie in jean jacket, laughing, unaware.\n[Shot 1 / 0-7s] Medium rooftop shot pushing into Shiba's close-up. Shiba lowers her can, breathes deep, and confesses: \"For four years I've been the friend you call at 2 a.m. — I need to say it before graduation. I love you.\"\n[Shot 2 / 7-14s] Reverse close-up on Collie's stunned face, pull to wide. Collie sets his beer down, gently answers: \"I always thought you knew — I've been waiting for you to say it for four years.\"\n[Style] Hyperrealistic anthropomorphic style, warm bokeh city lights, fairy-light rim.\n[Audio] Shiba: emotional female; Collie: warm mature male; BGM: acoustic guitar building; SFX: distant traffic, can clink.",
     "duration":"14s","aspect":"16:9",
     "tags":["romance-drama","confession","friends-to-lovers","rooftop","dialogue"]},
    {"title_en":"Old Grandpa Discovers His Pension Was Stolen",
     "sub":"pet-short-drama-stolen-pension",
     "prompt_en":"[Scene] Rural bank lobby at 10 a.m., fluorescent lights, marble counter, small queue behind.\n[Characters] Lead A: Grandpa Golden Retriever in old blue jacket with cane, shaky paws; Lead B: Bank teller Munchkin Cat in uniform, sympathetic; supporting: Grandson Husky beside grandpa, angry.\n[Shot 1 / 0-7s] Medium counter shot pushing into Grandpa's close-up. Grandpa taps the counter with cane, voice cracking: \"Miss, 60,000 gone from my card. I never told my PIN to anyone — how?\"\n[Shot 2 / 7-14s] Reverse close-up on Husky grandson checking the phone bank, pull to wide. Husky slams the phone on the counter: \"It's the loan-scam link from three days ago. I told Grandpa not to click. Let's file a report now.\"\n[Style] Hyperrealistic anthropomorphic style, cool bank light, marble reflection.\n[Audio] Grandpa: trembling elderly male; grandson: outraged young male; BGM: emotional strings; SFX: cane tap, phone slam.",
     "duration":"14s","aspect":"16:9",
     "tags":["family-drama","elderly","scam","bank","dialogue"]},
    {"title_en":"Overworked Nurse vs Rude Patient's Family",
     "sub":"pet-short-drama-rude-family",
     "prompt_en":"[Scene] Hospital ward at 11 p.m., blue night light, beeping monitors, IV drip.\n[Characters] Lead A: Nurse Beagle in blue scrubs, dark eye-bags, chart in paw; Lead B: Rude patient's daughter Poodle in fur coat, arms folded, entitled.\n[Shot 1 / 0-7s] Medium ward shot pushing into Poodle's close-up. Daughter jabs a finger: \"My father is a VIP. Why is his room 703 and not the presidential suite? Fix it in ten minutes.\"\n[Shot 2 / 7-14s] Reverse close-up on Beagle setting chart down, pull to wide. Nurse patiently replies: \"Miss, 703 is currently our best available. The presidential suite is used by ICU patient right now. Your father is stable — safety over ranking.\"\n[Style] Hyperrealistic anthropomorphic style, hospital cool blue, monitor green glow.\n[Audio] Daughter: entitled female; nurse: steady tired female; BGM: gentle piano; SFX: monitor beep, IV drip.",
     "duration":"14s","aspect":"16:9",
     "tags":["life-drama","hospital","entitlement","nurse","dialogue"]},
    {"title_en":"Boss Denies Overtime Pay — HR Steps In",
     "sub":"pet-short-drama-overtime-pay",
     "prompt_en":"[Scene] Company meeting room at 5 p.m., glass walls with blinds, oval table, HR folder open.\n[Characters] Lead A: Boss Rottweiler in dark suit, gold watch, arms crossed; Lead B: Employee Whippet in casual shirt, tired but firm; supporting: HR Corgi in beige suit, holding labor code.\n[Shot 1 / 0-7s] Medium meeting shot pushing into Rottweiler's close-up. Boss dismisses with a wave: \"Overtime is passion, not payable. You knew when you signed.\"\n[Shot 2 / 7-14s] Reverse close-up on HR Corgi opening the labor code book, pull to wide. HR reads calmly: \"Article 44 — overtime is compensable at 1.5x weekday, 2x weekend. Refusing is illegal. Board has been notified.\"\n[Style] Hyperrealistic anthropomorphic style, meeting-room cool light, book highlights.\n[Audio] Boss: arrogant deep male; employee: firm male; HR: authoritative female; BGM: tense strings resolving to calm; SFX: book slap, pen click.",
     "duration":"14s","aspect":"16:9",
     "tags":["office-drama","overtime","hr","labor-law","dialogue"]},
    {"title_en":"Wife Finds Suspicious Receipt in Husband's Coat",
     "sub":"pet-short-drama-suspicious-receipt",
     "prompt_en":"[Scene] Bedroom closet area at 9 p.m., warm bedside lamp, open wardrobe with coats, receipt in paw.\n[Characters] Lead A: Wife Ragdoll Cat in silk pajamas, receipt in paw, cold expression; Lead B: Husband Norwegian Forest Cat in home tee, guilty look.\n[Shot 1 / 0-7s] Medium bedroom shot pushing into Wife's close-up. Wife holds up the receipt: \"Two lipsticks at Chanel, size 6.5 fur coat at Prada — my birthday isn't for six months. Explain.\"\n[Shot 2 / 7-14s] Reverse close-up on Husband smiling relieved, pull to wide. Husband pulls a hidden box from behind: \"You caught me early. Happy 10-year anniversary tomorrow. The lipsticks are yours, the coat is for our daughter's graduation.\"\n[Style] Hyperrealistic anthropomorphic style, cozy bedroom warm tone, silk highlights.\n[Audio] Wife: sharp mature female shifting to soft; Husband: warm mature male; BGM: tense strings resolving to romantic piano; SFX: paper rustle, drawer open.",
     "duration":"14s","aspect":"16:9",
     "tags":["romance-drama","anniversary","misunderstanding","cats","dialogue"]},
    {"title_en":"Delivery Driver Argues With Rude Customer",
     "sub":"pet-short-drama-delivery-rude",
     "prompt_en":"[Scene] Apartment doorway at 1 p.m., harsh corridor light, delivery bag on floor with cold food.\n[Characters] Lead A: Delivery Border Collie in yellow uniform with helmet, sweaty; Lead B: Rude customer Persian Cat in silk robe, hair-curlers, angry face.\n[Shot 1 / 0-7s] Medium doorway shot pushing into Persian's close-up. Customer throws bag on floor: \"Twenty-five minutes late, food is cold. One-star review coming, plus complaint.\"\n[Shot 2 / 7-14s] Reverse close-up on the Border Collie picking up the bag calmly, pull to wide. Collie shows GPS screenshot: \"Your building's elevator was down 12 minutes, I climbed 22 floors. Here's the maintenance notice. If you still want to complain, I understand.\"\n[Style] Hyperrealistic anthropomorphic style, sterile corridor light, GPS screen glow.\n[Audio] Customer: shrill female; driver: composed young male; BGM: tense drums; SFX: bag drop, phone tap.",
     "duration":"14s","aspect":"16:9",
     "tags":["life-drama","delivery","complaint","dialogue","gig-economy"]},
    {"title_en":"Retired Gangster Recognizes His Barber From Prison",
     "sub":"pet-short-drama-gangster-barber",
     "prompt_en":"[Scene] Small barber shop at 3 p.m., red-and-blue striped pole outside, single leather chair, mirror wall.\n[Characters] Lead A: Retired gangster Rottweiler in black leather jacket, scar on cheek, sitting in chair; Lead B: Barber Cat in white apron, hands trembling with scissors.\n[Shot 1 / 0-7s] Medium chair shot pushing into Rottweiler's close-up. Gangster stares at the mirror, slowly: \"You look familiar. Cell block C, 2015. You were the kid who bandaged my ribs after the fight, weren't you?\"\n[Shot 2 / 7-14s] Reverse close-up on the Cat lowering scissors, pull to wide. Cat replies quietly: \"I remember. You told me get out and never come back. I opened this shop three years ago — you're my first old client.\"\n[Style] Hyperrealistic anthropomorphic style, barber-shop neon reflection, warm chair light.\n[Audio] Gangster: gravel deep male; barber: soft mature male; BGM: quiet cinematic pad; SFX: scissors snip, chair creak.",
     "duration":"14s","aspect":"16:9",
     "tags":["life-drama","gangster","barber","reunion","dialogue"]},
    {"title_en":"Broke Roommate Steals Food From the Fridge",
     "sub":"pet-short-drama-fridge-thief",
     "prompt_en":"[Scene] Shared apartment kitchen at 2 a.m., under-cabinet warm light, open fridge glowing.\n[Characters] Lead A: Roommate A Shiba Inu in pajamas holding a lunchbox with sticky note 'MINE', angry; Lead B: Roommate B Corgi caught red-pawed with chicken drumstick in mouth.\n[Shot 1 / 0-7s] Medium kitchen shot pushing into Shiba's close-up. Shiba flicks the light, shouts: \"Third night this week! My meal-prep — with a note — you eat it every time?\"\n[Shot 2 / 7-14s] Reverse close-up on Corgi finishing chewing, pull to wide. Corgi swallows: \"My paycheck is late. I'll transfer you 300 tomorrow. Please, one more drumstick — with tears in my eyes.\"\n[Style] Hyperrealistic anthropomorphic style, warm kitchen tone, fridge glow rim.\n[Audio] Shiba: shrill young male; Corgi: pleading young male; BGM: comedic tension; SFX: fridge hum, chew.",
     "duration":"14s","aspect":"16:9",
     "tags":["life-drama","roommates","food-theft","comedy","dialogue"]},
    {"title_en":"Doctor Delivers Bad News to Anxious Family",
     "sub":"pet-short-drama-doctor-bad-news",
     "prompt_en":"[Scene] Hospital consultation room at 4 p.m., cold fluorescent light, x-ray on light board, chairs facing each other.\n[Characters] Lead A: Doctor Border Collie in white coat, stethoscope, tired eyes; Lead B: Patient's wife Poodle in trenchcoat, hands trembling; Lead C: Patient's son Retriever in school hoodie, silent.\n[Shot 1 / 0-7s] Medium office shot pushing into Doctor's close-up. Doctor sets down chart, gently: \"The biopsy is back. It's stage III but treatable. Chemo starts in ten days, our team is with you.\"\n[Shot 2 / 7-14s] Reverse close-up on the Poodle's tears, pull to wide. Wife grasps son's paw, then looks up: \"How much do we need? We'll sell the house. We'll fight.\" Son nods, silent but firm.\n[Style] Hyperrealistic anthropomorphic style, clinical cool light, x-ray glow.\n[Audio] Doctor: warm mature female; wife: tremble female; son: silent; BGM: emotional strings; SFX: chart flip, sniffle.",
     "duration":"14s","aspect":"16:9",
     "tags":["life-drama","hospital","cancer","family","dialogue"]},
    {"title_en":"Sister-in-Law Demands Wedding Gift Money Back",
     "sub":"pet-short-drama-gift-money",
     "prompt_en":"[Scene] Family living room at 6 p.m., orange sunset through curtains, tea table with fruit, family photos on wall.\n[Characters] Lead A: Bride's Sister-in-Law Chow Chow in red coat, cold face; Lead B: Bride Bichon in casual sweater, calm; supporting: Groom Husky beside bride, quiet.\n[Shot 1 / 0-7s] Medium living-room shot pushing into Chow Chow's close-up. Sister-in-law slams a red envelope on the table: \"The 6666 I gave you at your wedding — my mother-in-law wants it back. Business is bad, times change.\"\n[Shot 2 / 7-14s] Reverse close-up on Bichon pouring tea, pull to wide. Bichon pushes back the envelope with a smile: \"I already used it for the kids' school. But here's 8888 from my own savings — for auntie. Family is family.\"\n[Style] Hyperrealistic anthropomorphic style, warm sunset tone, tea steam.\n[Audio] Sister-in-law: cold sharp female; Bride: warm calm female; BGM: tense to warm resolution; SFX: envelope drop, teacup clink.",
     "duration":"14s","aspect":"16:9",
     "tags":["family-drama","in-laws","money","wedding","dialogue"]},
]

def slugify(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+","-",s)
    s = re.sub(r"-+","-",s).strip("-")
    return s

def build_json(raw_path, out_path):
    with open(raw_path,"r",encoding="utf-8") as f:
        raw = json.load(f)

    prompts = []
    used_slugs = set()

    # palm mini baby
    for i, en in enumerate(PALM_MINI_BABY):
        zh_item = raw["palm_mini_baby"][i]
        base = slugify(en["title_en"])
        slug = base
        n = 2
        while slug in used_slugs:
            slug = f"{base}-{n}"; n += 1
        used_slugs.add(slug)
        prompts.append({
            "slug": slug,
            "title_en": en["title_en"],
            "title_zh": zh_item["场景描述"],
            "category": "video",
            "sub_category": "mini-palm-baby",
            "prompt_en": en["prompt_en"],
            "prompt_zh": zh_item["完整提示词（10秒）"],
            "compatible_tools": ["sora","veo-3","kling","jimeng","pixverse","hailuo","vidu"],
            "aspect_ratio": "9:16",
            "duration": "10s",
            "difficulty": "intermediate",
            "tags": en["tags"],
            "preview_urls": [],
            "version": "1.0",
            "last_updated": "2026-07-18"
        })

    # natural disaster
    for i, en in enumerate(DISASTER):
        zh_item = raw["natural_disaster"][i]
        base = slugify(en["title_en"])
        slug = base
        n = 2
        while slug in used_slugs:
            slug = f"{base}-{n}"; n += 1
        used_slugs.add(slug)
        # extract duration from zh e.g. "5秒" / "8秒" / "10秒"
        m = re.search(r"(\d+)\s*秒", zh_item["完整AI提示词（直接投喂即梦）"])
        dur = f"{m.group(1)}s" if m else "5s"
        prompts.append({
            "slug": slug,
            "title_en": en["title_en"],
            "title_zh": zh_item["名称"],
            "category": "video",
            "sub_category": "natural-disaster",
            "prompt_en": en["prompt_en"],
            "prompt_zh": zh_item["完整AI提示词（直接投喂即梦）"],
            "compatible_tools": ["sora","veo-3","kling","jimeng","hailuo","vidu","runway-gen3","luma-dream-machine"],
            "aspect_ratio": "16:9",
            "duration": dur,
            "difficulty": "advanced",
            "tags": en["tags"],
            "preview_urls": [],
            "version": "1.0",
            "last_updated": "2026-07-18"
        })

    # pet shortdrama
    for i, en in enumerate(DRAMA):
        zh_item = raw["pet_shortdrama"][i]
        base = slugify(en["title_en"])
        slug = base
        n = 2
        while slug in used_slugs:
            slug = f"{base}-{n}"; n += 1
        used_slugs.add(slug)
        prompts.append({
            "slug": slug,
            "title_en": en["title_en"],
            "title_zh": zh_item["短剧标题"],
            "category": "video",
            "sub_category": "pet-short-drama",
            "prompt_en": en["prompt_en"],
            "prompt_zh": zh_item["完整AI视频提示词"],
            "compatible_tools": ["sora","veo-3","kling","jimeng","hailuo","runway-gen3"],
            "aspect_ratio": en.get("aspect","16:9"),
            "duration": en.get("duration","14s"),
            "difficulty": "advanced",
            "tags": en["tags"],
            "preview_urls": [],
            "version": "1.0",
            "last_updated": "2026-07-18"
        })

    with open(out_path,"w",encoding="utf-8") as f:
        json.dump(prompts, f, ensure_ascii=False, indent=2)
    return prompts

if __name__ == "__main__":
    p = build_json("/app/data/所有对话/主对话/海外AI提示词站/_raw_prompts.json",
                   "/app/data/所有对话/主对话/海外AI提示词站/_others_en.json")
    print("wrote", len(p), "others; palm=50 disaster=30 drama=20 => sum 100 expected")
