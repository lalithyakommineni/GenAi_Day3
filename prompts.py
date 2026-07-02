from config import BRAND_TONES

# Few-shot examples per brand tone for tagline generation
FEW_SHOT_EXAMPLES = {
    "Eco-friendly & Warm": [
        {"product": "Bamboo Water Bottle", "audience": "Eco-conscious millennials", "tagline": "Sip sustainably, live beautifully."},
        {"product": "Organic Skincare", "audience": "Natural beauty lovers", "tagline": "Pure earth, radiant you."},
    ],
    "Premium": [
        {"product": "Swiss Watch", "audience": "Affluent professionals", "tagline": "Precision crafted for those who lead."},
        {"product": "Leather Briefcase", "audience": "Executive business users", "tagline": "Excellence is in the details."},
    ],
    "Playful": [
        {"product": "Kids Backpack", "audience": "Parents of school children", "tagline": "Adventure packed, smile guaranteed!"},
        {"product": "Board Game", "audience": "Families and friends", "tagline": "Laugh more, play forever!"},
    ],
    "Luxury": [
        {"product": "Diamond Perfume", "audience": "High-net-worth individuals", "tagline": "Where desire meets timeless elegance."},
        {"product": "Penthouse Suite", "audience": "Ultra-luxury travelers", "tagline": "Above the world, beyond imagination."},
    ],
    "Professional": [
        {"product": "Project Management Software", "audience": "Enterprise teams", "tagline": "Streamline work. Amplify results."},
        {"product": "Business Analytics Platform", "audience": "Data-driven executives", "tagline": "Clarity in complexity. Decisions with confidence."},
    ],
}

TONE_TO_IMAGE_STYLE = {
    "Eco-friendly & Warm": "watercolour illustration, natural colors, golden sunlight, organic textures, lush greenery",
    "Premium": "photorealistic luxury product photography, studio lighting, high-end commercial",
    "Playful": "bright flat illustration, bold colors, fun graphic design, cartoon-inspired",
    "Luxury": "cinematic premium advertisement, deep shadows, dramatic lighting, opulent setting",
    "Professional": "clean modern commercial photography, minimalist, corporate, sharp focus",
}

TAGLINE_SYSTEM_PROMPT = (
    "You are an award-winning creative director. Generate ONE memorable campaign tagline. "
    "Maximum 10 words. No hashtags. Match the selected brand tone."
)

BLOG_SYSTEM_PROMPT = (
    "You are an expert content strategist writing for the specified audience. "
    "Write exactly 200 words. Naturally include the provided tagline. "
    "Be persuasive, engaging, and professional."
)

SOCIAL_SYSTEM_PROMPT = (
    "You are a social media expert. Return ONLY valid JSON with no markdown, no explanations. "
    'Schema: {"twitter":"","instagram":"","linkedin":""}. '
    "Twitter ≤280 chars. Instagram ≤2200 chars. LinkedIn ≤700 chars. Match the brand tone."
)

VIDEO_MOTION_PROMPT = (
    "Use the uploaded hero image as the first frame. "
    "The product remains perfectly still throughout the shot. "
    "Perform a slow cinematic push-in toward the product. "
    "Golden-hour sunlight gradually shifts across the surface. "
    "Leaves drift naturally through the foreground. "
    "Soft breeze moves surrounding foliage. "
    "Tiny dust particles shimmer in the light. "
    "Maintain realistic reflections. "
    "Finish with a luxurious close-up emphasizing the product texture. "
    "Style: Photorealistic, luxury commercial, Apple-style advertisement, HDR, ultra-detailed, realistic lighting."
)

VIDEO_NEGATIVE_PROMPT = (
    "No deformation, no flickering, no label distortion, no camera shake, "
    "no duplicated objects, no watermark, no text, no AI artifacts."
)


def build_tagline_messages(product: str, audience: str, tone: str) -> list:
    examples = FEW_SHOT_EXAMPLES.get(tone, [])
    few_shot = ""
    for ex in examples:
        few_shot += f"Product: {ex['product']}, Audience: {ex['audience']} → Tagline: {ex['tagline']}\n"

    user_content = (
        f"{few_shot}"
        f"Product: {product}, Audience: {audience}, Tone: {tone} → Tagline:"
    )
    return [
        {"role": "system", "content": TAGLINE_SYSTEM_PROMPT},
        {"role": "user", "content": user_content},
    ]


def build_blog_messages(product: str, audience: str, tone: str, tagline: str) -> list:
    user_content = (
        f"Write a 200-word blog introduction for:\n"
        f"Product: {product}\nAudience: {audience}\nTone: {tone}\n"
        f"Include this tagline naturally: \"{tagline}\""
    )
    return [
        {"role": "system", "content": BLOG_SYSTEM_PROMPT},
        {"role": "user", "content": user_content},
    ]


def build_social_messages(product: str, audience: str, tone: str, tagline: str) -> list:
    user_content = (
        f"Create social media posts for:\n"
        f"Product: {product}\nAudience: {audience}\nTone: {tone}\nTagline: {tagline}\n"
        "Return ONLY the JSON object."
    )
    return [
        {"role": "system", "content": SOCIAL_SYSTEM_PROMPT},
        {"role": "user", "content": user_content},
    ]


def build_image_prompt(product: str, tagline: str, tone: str) -> str:
    style = TONE_TO_IMAGE_STYLE.get(tone, "clean commercial photography")
    return (
        f"{product} displayed as the hero object. {style}. "
        f"Centered hero product, shallow depth of field, professional advertising composition, "
        f"golden hour lighting, 16:9 aspect ratio, photorealistic. "
        f"Campaign concept: {tagline}. "
        "No people. No text. No logos. No watermark."
    )
