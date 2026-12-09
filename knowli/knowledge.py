"""Teaching content + material tips used by the About page, the Checker and the Quiz."""
import re

ABOUT = {
    "recyclable": "Materials that can be collected, cleaned and turned into new products "
                  "(e.g. a plastic bottle becomes a fibre, an old newspaper becomes new paper).",
    "non_recyclable": "Materials that cannot be reprocessed easily or safely: they are dirty, "
                      "mixed with other materials, hazardous, or simply have no recycling route.",
    "rules": [
        "Keep it CLEAN and DRY: food, grease and wetness spoil a whole batch.",
        "Keep it EMPTY: empty bottles, cans and tubs before binning.",
        "Do NOT mix materials: plastic-coated, foil-lined or laminated items are hard to separate.",
        "When in doubt, check your local collection rules - they differ from city to city.",
    ],
    "three_rs": ["Reduce - use less", "Reuse - use again", "Recycle - make new things"],
    "categories": [
        {"name": "Paper & Cardboard", "icon": "📦", "yes": ["Newspaper", "Cardboard box", "Office paper", "Magazine"],
         "no": ["Greasy pizza box", "Used tissue", "Wax-coated paper", "Laminated paper"]},
        {"name": "Plastic", "icon": "🧴", "yes": ["PET water bottle", "HDPE milk jug", "Clean food tub", "Plastic bucket"],
         "no": ["Chips packet", "Cling film", "Plastic sachet", "Disposable cutlery"]},
        {"name": "Glass", "icon": "🫙", "yes": ["Glass bottle", "Glass jar", "Jam jar", "Olive-oil bottle"],
         "no": ["Mirror glass", "Window glass", "Ceramic mug", "Light bulb"]},
        {"name": "Metal", "icon": "🥫", "yes": ["Aluminium can", "Steel tin", "Copper wire", "Metal lid"],
         "no": ["Soiled foil", "Aerosol can with contents", "Rusted contaminated metal", "Used syringe"]},
        {"name": "Food & Hygiene", "icon": "🍌", "yes": [],
         "no": ["Fruit peels", "Eggshells", "Diaper", "Face mask"]},
    ],
}

EXAMPLES = ["glass jar", "greasy pizza box", "aluminium can", "used tissue", "plastic water bottle",
            "chips packet", "steel spoon", "laminated paper"]

# (name, regex of keywords, bin, tip) - first match wins, so riskier categories come first.
MATERIALS = [
    ("Hazardous / medical", r"\b(syringe|medical|asbestos|battery|batteries|electronic|e-waste|fluorescent|bulb|chemical|gas|bandage|paint)",
     "Special collection", "Never put in normal bins. Hand over to a hazardous-waste or medical-waste collection point."),
    ("Food & organic", r"\b(peel|peels|scraps|eggshell|eggshells|tea|coffee|food scraps|hair|dust)\b",
     "Wet / compost bin", "Organic waste is not recyclable, but it can be composted."),
    ("Hygiene", r"\b(tissue|diaper|sanitary|napkin|mask|gloves|toothbrush|floss|swab|cotton (bud|pad|swab)|toilet|razor)",
     "General waste", "Wrap it and place it in general waste. Never in the recycling bin."),
    ("Glass", r"\bglass|\bjar|\bbottle.*glass", "Dry recycling bin",
     "Rinse and keep lids separate. Mirrors, window glass and ceramics are NOT recyclable with bottles."),
    ("Metal", r"\b(aluminium|aluminum|steel|iron|copper|brass|tin|metal|foil|can)\b", "Dry recycling bin",
     "Empty and rinse. Clean cans and scrap are valuable; soiled foil and pressurised cans are not accepted."),
    ("Plastic", r"\b(plastic|pet|hdpe|pp|bottle|tub|bucket|crate|container|cutlery|straw|wrapper|packet|sachet|film)",
     "Dry recycling bin", "Rinse, dry and check the number: PET (1), HDPE (2) and PP (5) are the most accepted. Soft films and sachets rarely are."),
    ("Paper & cardboard", r"\b(paper|cardboard|carton|paperboard|newspaper|magazine|envelope|book|notebook|box|folder|poster|label)",
     "Dry recycling bin", "Keep it dry and clean and flatten boxes. Grease, wax, foil and plastic coatings make paper non-recyclable."),
]

BAD_CUES = ["used", "greasy", "soiled", "contaminated", "wet", "laminated", "coated", "lined", "wax", "mixed",
            "composite", "broken", "residue", "dirty", "disposable", "thermocol", "foam", "mouldy", "oil", "chemical", "foil-"]
GOOD_CUES = ["clean", "empty", "dry", "pet", "hdpe", "aluminium", "steel", "glass", "cardboard", "paper"]


def material_info(text: str, recyclable: bool) -> dict:
    for name, rx, bin_, tip in MATERIALS:
        if re.search(rx, text):
            break
    else:
        name, bin_, tip = "General item", "General waste", "Not enough information. Check local rules."
    if not recyclable and bin_ == "Dry recycling bin":
        bin_ = "General waste"
        tip = "This looks like " + name.lower() + " but it is dirty, coated or mixed, so it can't be recycled. " + tip
    if recyclable and bin_ in ("General waste", "Special collection"):
        bin_ = "Dry recycling bin"
    return {"material": name, "bin": bin_, "tip": tip}


def reasons(text: str, recyclable: bool) -> list:
    out = []
    for w in BAD_CUES:
        if w in text:
            out.append(f"'{w.strip('-')}' usually means it is dirty, coated or mixed, which blocks recycling.")
    if recyclable:
        out = [f"'{w}' is a good sign: single, clean material." for w in GOOD_CUES if re.search(rf"\b{w}\b", text)] or out
    return out[:3]
