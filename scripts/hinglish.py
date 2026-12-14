"""Turn the Hindi narration of the maths course into Hinglish.

Book words, numbers, colours, shapes and maths words are said in English (written in Latin
letters, which the Hindi voice reads with an Indian-English accent); Hindi stays only to explain.
Each new heading (the book's English line) is read first, so every exercise starts in English.
"""
import re

HI_NUM = ("शून्य एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस "
          "इक्कीस बाईस तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस "
          "छत्तीस सैंतीस अड़तीस उनतालीस चालीस इकतालीस बयालीस तैंतालीस चवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस "
          "उनचास पचास इक्यावन बावन तिरपन चौवन पचपन छप्पन सत्तावन अट्ठावन उनसठ साठ इकसठ बासठ तिरसठ चौंसठ पैंसठ "
          "छियासठ सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर चौहत्तर पचहत्तर छिहत्तर सतहत्तर अठहत्तर उन्यासी "
          "अस्सी इक्यासी बयासी तिरासी चौरासी पचासी छियासी सत्तासी अट्ठासी नवासी नब्बे इक्यानवे बानवे तिरानवे "
          "चौरानवे पचानवे छियानवे सत्तानवे अट्ठानवे निन्यानवे सौ").split()
_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def en_num(n):
    if n == 100:
        return "hundred"
    if n < 20:
        return _ONES[n]
    return _TENS[n // 10] + ("" if n % 10 == 0 else "-" + _ONES[n % 10])


NUM = {w: en_num(i) for i, w in enumerate(HI_NUM)}

# longest first so phrases win over single words
WORDS = {
    "स्टैच्यू ऑफ़ यूनिटी": "Statue of Unity", "लेट अस डू": "let us do", "थिंक एंड": "think and", "मैंगो ट्रीट": "Mango Treat",
    "वन टू थ्री": "one, two, three", "वन, टू, थ्री": "one, two, three", "माय डे": "my day", "टेन फ़्रेम": "ten frame", "टेडी बियर": "teddy bear",
    "इंग्लिश": "English", "अंग्रेज़ी": "English", "फ़ाइव": "five", "ज़ीरो": "zero", "राउंड": "round", "लॉन्ग": "long",
    "स्फ़ीयर": "sphere", "सिलिंडर": "cylinder", "क्यूबॉइड": "cuboid", "कोन": "cone", "गिफ़्ट": "gift", "इरेज़र": "eraser",
    "रोल": "roll", "स्लाइड": "slide", "कैरम": "carrom", "स्ट्राइकर": "striker", "सेम": "same", "लेडीबग": "ladybug",
    "हैंडी": "handy", "पैक": "pack", "इक्वल्स": "equals", "काउंट": "count", "स्टॉप": "stop", "हैंडस्पैन": "handspan",
    "आइसक्रीम": "ice cream", "गमबूट": "gumboots", "फ़ोर": "four", "सिक्स": "six", "सेवन": "seven", "एट": "eight",
    "नाइन": "nine", "टेन": "ten", "नंबर्स": "numbers", "नंबर": "number", "प्लस": "plus", "माइनस": "minus",
    "बराबर": "equal", "दहाई": "tens", "इकाई": "ones", "संख्याएँ": "numbers", "संख्याओं": "numbers", "संख्या": "number",
    "फ़्रेम": "frame", "पैटर्न": "pattern", "प्रोजेक्ट": "project", "पेंसिलें": "pencils", "पेंसिल": "pencil",
    "बोतलें": "bottles", "बोतलों": "bottles", "बोतल": "bottle", "गेंदें": "balls", "गेंदों": "balls", "गेंद": "ball",
    "कारें": "cars", "कारों": "cars", "कार": "car", "गुड़ियाँ": "dolls", "गुड़ियों": "dolls", "बटनों": "buttons",
    "बटन": "buttons", "सिक्के": "coins", "सिक्कों": "coins", "सिक्का": "coin", "नोट": "note", "रुपये": "rupees",
    "रुपया": "rupee", "कार्ड": "card", "ब्लॉक": "blocks", "स्कूल": "school", "मग": "mug", "जग": "jug",
    "बाल्टी": "bucket", "गिलास": "glass", "कप": "cup", "प्लेटें": "plates", "प्लेट": "plate", "केतली": "kettle",
    "टोपी": "cap", "बैग": "bag", "क्रेट": "crate", "टिक": "tick", "लाइन": "line", "सीटें": "seats", "सीट": "seat",
    "बॉक्स": "box", "फ़ुटबॉल": "football", "रोबोट": "robot", "ड्रॉइंग": "drawing", "शीट": "sheet", "बोर्ड": "board",
    "क्रेयॉन": "crayon", "डिज़ाइन": "design", "स्केल": "scale", "ब्लैकबोर्ड": "blackboard", "पेन": "pen", "क्लिप": "clip",
    "स्टूल": "stool", "फ़ोटो": "photo", "टीचर": "teacher", "पिकनिक": "picnic", "पार्क": "park",
    "लाल": "red", "नीला": "blue", "नीले": "blue", "नीली": "blue", "हरा": "green", "हरे": "green", "हरी": "green",
    "पीला": "yellow", "पीले": "yellow", "पीली": "yellow", "गुलाबी": "pink", "नारंगी": "orange", "काला": "black",
    "काले": "black", "सफ़ेद": "white", "बैंगनी": "purple",
    "त्रिभुज": "triangle", "वर्ग": "square", "षट्भुज": "hexagon", "शंकु": "cone", "बेलन": "cylinder",
    "गर्मी": "summer", "सर्दी": "winter", "बरसात": "monsoon", "बसंत": "spring", "मौसम": "season",
    "सुबह": "morning", "दोपहर": "afternoon", "शाम": "evening", "रात": "night",
}
LETTERS = {"ए": "A", "बी": "B", "सी": "C", "डी": "D", "ई": "E", "एफ़": "F", "आर": "R", "एस": "S"}
KEEP_EK = ("ही", "जैसे", "जैसा", "जैसी", "तरफ़", "बार", "चीज़", "दूसरे", "दूसरा", "साथ")

DEV = "\u0900-\u0963\u0966-\u097F"
_L, _R = f"(?<![{DEV}])", f"(?![{DEV}])"


def _sub_words(t):
    for hi, en in sorted(WORDS.items(), key=lambda kv: -len(kv[0])):
        t = re.sub(_L + re.escape(hi) + _R, en, t)
    return t


def _sub_nums(t):
    def rep(m):
        w = m.group(0)
        if w == "एक":
            # only the number "one" (in a count or an answer); "एक बच्चा" = "a child" stays Hindi
            after = t[m.end():m.end() + 2].lstrip(" ")
            before = t[:m.start()].rstrip()
            if not (after[:1] in ("", ",", "।", "!", "?", "—", ".") or t[m.end():].lstrip().startswith("से ") or before.endswith(("—", ",")) and after[:1] in ("", ",", "।")):
                return w
        if w == "दो":
            prev = t[:m.start()].rstrip().split(" ")[-1] if m.start() else ""
            if prev in ("रोक", "बता", "रख", "कर", "दे", "छोड़", "भर", "लगा"):
                return w
        return NUM[w]
    pat = _L + "(" + "|".join(sorted(NUM, key=len, reverse=True)) + ")" + _R
    return re.sub(pat, rep, t)


def _sub_letters(t):
    for hi, en in LETTERS.items():
        t = re.sub(_L + re.escape(hi) + r"(?=\s*[—।,.])", en, t)
    return t


FIRST = {"एक दहाई": "one ten", "एक इकाई": "one", "हर सिक्के": "हर coin"}


def convert(text):
    for hi, en in FIRST.items():
        text = text.replace(hi, en)
    return _sub_letters(_sub_nums(_sub_words(text)))


def hinglish_chapter(d):
    prev = None
    for i, sl in enumerate(d["slides"]):
        say = convert(sl.get("narration", ""))
        h = sl.get("heading", "")
        if 0 < i < len(d["slides"]) - 1 and h and h != prev and re.search("[A-Za-z]", h):
            head = re.sub(r"\s*—\s*", ", ", h.replace("___", "dash")).strip()
            mlet = re.match(r"([A-F])\.\s", head)
            if mlet:  # the heading already says the exercise letter
                say = re.sub(r"^" + mlet.group(1) + r"\s*[.—,]\s*", "", say)
            if head.lower().rstrip(".?!") not in say.lower():
                say = head + ("" if head[-1] in ".?!" else ".") + " " + say
        sl["narration"] = say
        prev = h
    return d
