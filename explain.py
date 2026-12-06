TEXT = {
    "en": {
        "need_two": "At least 2 bills with units are needed to compare.",
        "up": "Usage is up {p}%",
        "down": "Usage is down {p}%, good news",
        "same": "Usage is about the same ({p}%)",
        "reasons_up": [
            "Hot season: AC / cooler / fan used more",
            "A new appliance (geyser, fridge, motor) may have been added",
            "More people at home / longer shop hours",
            "This bill may cover a few more days",
        ],
        "tips_up": [
            "Keep the AC at 24-26 degrees",
            "Switch off TV and chargers left on standby",
            "Use geyser / motor only when needed",
            "Replace old fans / fridge with star-rated ones",
        ],
        "reasons_down": [
            "Less AC / heater use",
            "Nobody may have been home for a while",
            "This bill may cover a few fewer days",
        ],
        "tips_down": ["Keep up the same habits"],
        "reasons_same": ["No big change"],
        "tips_same": ["Use Limit check to track usage mid-cycle"],
        "note": "These are only possible reasons. The real cause cannot be seen from the bill.",
    },
    "ta": {
        "need_two": "ஒப்பிட குறைந்தது 2 பில்கள் (யூனிட்களுடன்) தேவை.",
        "up": "பயன்பாடு {p}% அதிகரித்துள்ளது",
        "down": "பயன்பாடு {p}% குறைந்துள்ளது, நல்லது",
        "same": "பயன்பாடு கிட்டத்தட்ட அதே ({p}%)",
        "reasons_up": [
            "வெயில் காலம்: AC / கூலர் / மின்விசிறி அதிகம் பயன்படுத்தியிருக்கலாம்",
            "புதிய சாதனம் (கீசர், ஃபிரிட்ஜ், மோட்டார்) சேர்ந்திருக்கலாம்",
            "வீட்டில் ஆட்கள் / கடையில் நேரம் அதிகரித்திருக்கலாம்",
            "இந்த பில்லில் நாட்கள் சற்று அதிகமாக இருக்கலாம்",
        ],
        "tips_up": [
            "AC-ஐ 24-26 டிகிரியில் வைக்கவும்",
            "ஸ்டாண்ட்பையில் உள்ள டிவி, சார்ஜரை அணைக்கவும்",
            "கீசர் / மோட்டாரை தேவைப்படும்போது மட்டும் பயன்படுத்தவும்",
            "பழைய மின்விசிறி / ஃபிரிட்ஜை ஸ்டார் ரேட்டிங் உள்ளதாக மாற்றலாம்",
        ],
        "reasons_down": [
            "AC / ஹீட்டர் பயன்பாடு குறைவு",
            "வீட்டில் ஆட்கள் இல்லாமல் இருந்திருக்கலாம்",
            "இந்த பில்லில் நாட்கள் சற்று குறைவாக இருக்கலாம்",
        ],
        "tips_down": ["இதே பழக்கத்தைத் தொடருங்கள்"],
        "reasons_same": ["பெரிய மாற்றம் இல்லை"],
        "tips_same": ["சுழற்சியின் நடுவில் Limit check மூலம் கண்காணியுங்கள்"],
        "note": "இவை சாத்தியமான காரணங்கள் மட்டுமே. உண்மையான காரணம் பில்லில் தெரியாது.",
    },
    "tg": {
        "need_two": "Compare panna kuraindhadhu 2 bills (units-oda) venum.",
        "up": "Usage {p}% yerirukku",
        "down": "Usage {p}% kuraindhirukku, nalla vishayam",
        "same": "Usage approx same ({p}%)",
        "reasons_up": [
            "Veyil kaalam: AC / cooler / fan adhigam use aagirukkalam",
            "Pudhu appliance (geyser, fridge, motor) serndhirukkalam",
            "Veetla aal / shop-la neram adhigam aagirukkalam",
            "Indha bill-la naal ennikkai konjam adhigam irukkalam",
        ],
        "tips_up": [
            "AC-a 24-26 degree-la vainga",
            "Standby-la irukkura TV, charger-a off pannunga",
            "Geyser / motor-a thevaiyaana neram mattum use pannunga",
            "Pazhaya fan / fridge-a star-rated model-a maathalaam",
        ],
        "reasons_down": [
            "Kuraivaana AC / heater use",
            "Veetla yaarum illaama irundhirukkalam",
            "Indha bill-la naal ennikkai konjam kuraivaa irukkalam",
        ],
        "tips_down": ["Idhe pazhakkatha thodarunga"],
        "reasons_same": ["Periya maatram illa"],
        "tips_same": ["Limit check use panni cycle naduvula track pannunga"],
        "note": "Idhu possible reasons mattum. Unmaiyaana kaaranam bill-la theriyaadhu.",
    },
}


def explain(bills, lang="en"):  # latest bill first
    t = TEXT.get(lang, TEXT["en"])
    known = [b for b in bills if b["units"]]
    if len(known) < 2:
        return {"message": t["need_two"]}
    last, prev = known[0], known[1]
    change = round((last["units"] - prev["units"]) / prev["units"] * 100, 1)
    out = {"change_percent": change, "last_units": last["units"], "prev_units": prev["units"]}
    if change >= 20:
        kind, p = "up", change
    elif change <= -20:
        kind, p = "down", abs(change)
    else:
        kind, p = "same", change
    out["headline"] = t[kind].format(p=p)
    out["possible_reasons"] = t["reasons_" + kind]
    out["tips"] = t["tips_" + kind]
    out["note"] = t["note"]
    return out
