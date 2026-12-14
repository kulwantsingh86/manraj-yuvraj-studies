"""Class 1 Maths course (Joyful Mathematics, Class 1) — one video per chapter, Hindi teacher voice.

Every exercise of the book is asked on screen, the child gets time to think, then it is solved.
On-screen words follow the book (English); the teacher explains in Hindi (English words written
in Devanagari so the Hindi voice says them clearly). Run:  python scripts/make_maths1.py
Book notes: notes/maths1-book-notes.md
"""
import os
import yaml

THEMES = ["sunny", "sky", "leaf"]


def S(say, h=None, rows=None, text=None, opts=None, ans=None, pause=1.2, theme=None, **kw):
    s = {}
    if h:
        s["heading"] = h
    if rows:
        s["rows"] = rows
    if opts:
        s["options"] = opts
    if ans is not None:
        s["answer"] = ans
    if text:
        s["text"] = text
        s["text_size"] = kw.pop("text_size", 62)
    if theme:
        s["theme"] = theme
    s["narration"] = say
    s["pause"] = pause
    s.update(kw)
    return s


def QA(h, rows, q, a, opts=None, ans=None, text=None, arows=None, atext=None, think=3.0, theme="leaf"):
    """Question (child thinks), then the solved answer."""
    return [S(q + " सोचिए।", h=h, rows=rows, opts=opts, text=text, pause=think, theme=theme),
            S(a, h=h, rows=arows or rows, opts=opts, ans=ans, text=atext or text, pause=1.2, theme=theme)]


def chapter(n, en, hi, slides, nxt, about):
    intro = S(f"नमस्ते बच्चो! आज हम गणित का अध्याय {n} पढ़ेंगे — {hi}। "
              f"इसमें हम {about} सीखेंगे। तो चलिए, शुरू करते हैं!",
              h=f"अध्याय {n}", rows=[[f"T:{en}"]], text=hi, text_size=80, theme="sunny", pause=1)
    end = S(f"शाबाश बच्चो! आज आपने {about} सीखा। " + (f"अगले वीडियो में हम पढ़ेंगे — {nxt}। फिर मिलेंगे!" if nxt else
                                                    "आपने पूरी किताब पूरी कर ली। फिर मिलेंगे!"),
            h="शाबाश बच्चो!", rows=[["emoji:⭐"]], text=(f"अगला: {nxt}" if nxt else "बहुत बढ़िया!"),
            text_size=66, theme="sunny", pause=2)
    return dict(
        title=f"कक्षा 1 गणित — अध्याय {n}",
        theme="sunny",
        narration_language="hi",
        tts_engine="google",
        speed=1.1,
        zoom=False,
        youtube_title=f"Class 1 Maths Chapter {n}: {en} | {hi} | हिंदी में",
        youtube_description=(
            f"कक्षा 1 गणित, अध्याय {n} — {en} ({hi})। किताब के हर पेज और हर अभ्यास को हल करके समझाया गया है।\n"
            f"Class 1 Mathematics (Joyful Mathematics) Chapter {n}: {en} — every page and exercise explained "
            f"in Hindi with solved answers.\n\n#Class1Maths #JoyfulMathematics #MathsInHindi #KidsLearning"),
        slides=[intro] + slides + [end],
    )


# ---------------------------------------------------------------- chapter 1
def ch1():
    s = []
    s.append(S("किताब में एक प्यारी सी कविता है — फ़री कैट। एक बच्चा अपनी रोएँदार बिल्ली को ढूँढ रहा है। "
               "बिल्ली कभी किसी चीज़ के ऊपर छिपती है, कभी नीचे, कभी अंदर। आओ, बिल्ली के साथ जगह बताने वाले शब्द सीखें।",
               h="Let us Sing — Finding the Furry Cat", rows=[["emoji:🐈"]], theme="sky"))
    words = [
        ("on", "पर", "🐈", "🚗", "बिल्ली कार के ऊपर बैठी है। इसे इंग्लिश में कहते हैं — ऑन। कैट इज़ ऑन द कार।"),
        ("under", "नीचे", "🐈", "🛏️", "अब बिल्ली बिस्तर के नीचे छिपी है। नीचे को कहते हैं — अंडर। कैट इज़ अंडर द बेड।"),
        ("inside", "अंदर", "🐈", "🧺", "बिल्ली टोकरी के अंदर है। अंदर को कहते हैं — इनसाइड।"),
        ("outside", "बाहर", "🐈", "🏠", "बिल्ली घर के बाहर खड़ी है। बाहर को कहते हैं — आउटसाइड।"),
        ("above", "ऊपर (हवा में)", "🎩", "🐈", "टोपी बिल्ली के ऊपर है, पर उसे छू नहीं रही। इसे कहते हैं — अबव।"),
        ("below", "नीचे", "🐈", "🧶", "ऊन का गोला ऊपर है और बिल्ली उसके नीचे है। इसे कहते हैं — बिलो।"),
        ("near", "पास", "🐈", "🌳", "बिल्ली पेड़ के पास है। पास को कहते हैं — नियर।"),
        ("far", "दूर", "🐈", "🌳", "अब बिल्ली पेड़ से दूर है। दूर को कहते हैं — फ़ार।"),
    ]
    for i, (en, hi, a, b, say) in enumerate(words):
        rel = {"above": "above", "below": "under"}.get(en, en)
        s.append(S(say, h=f"{en} — {hi}", rows=[[f"pos:{a}:{rel}:{b}"], [f"T:{en}"]], theme=THEMES[i % 3]))
    s.append(S("कविता में आया — बिल्ली जार की बॉटम यानी तली पर खुरच रही थी, और कार के टॉप यानी सबसे ऊपर खेल रही थी। "
               "टॉप मतलब सबसे ऊपर, बॉटम मतलब सबसे नीचे।",
               h="top — bottom", rows=[["T:top"], ["emoji:🫙"], ["T:bottom"]], theme="sunny"))
    # Look at the pictures of the poem and encircle the correct word.
    s.append(S("अब किताब का पहला अभ्यास। कविता की तस्वीरें देखो और सही शब्द पर गोला लगाओ।",
               h="Encircle the correct word", rows=[["emoji:✏️"]], theme="leaf"))
    s += QA("A. The red ball is ___ the bed.", [["pos:🔴:under:🛏️"]],
            "लाल गेंद बिस्तर के — अबव है, अंडर है, या ऑन है?",
            "सही जवाब है — अंडर। लाल गेंद बिस्तर के नीचे है। द रेड बॉल इज़ अंडर द बेड।",
            opts=["above", "under", "on"], ans=1)
    s += QA("B. The cat is ___ the car.", [["pos:🐈:on:🚗"]],
            "बिल्ली कार के — इनसाइड है, आउटसाइड है, या ऑन है?",
            "सही जवाब है — ऑन। बिल्ली कार के ऊपर बैठी है। द कैट इज़ ऑन द कार।",
            opts=["inside", "outside", "on"], ans=2)
    s += QA("C. The man is lying ___ the tree.", [["pos:🧑:under:🌳"]],
            "आदमी पेड़ के — अंडर लेटा है, इनसाइड लेटा है, या ऑन लेटा है?",
            "सही जवाब है — अंडर। आदमी पेड़ के नीचे छाँव में लेटा है।",
            opts=["under", "inside", "on"], ans=0)
    s += QA("D. The cow is ___ the house.", [["pos:🐄:outside:🏠"]],
            "गाय घर के — इनसाइड है, टॉप ऑफ़ है, या आउटसाइड है?",
            "सही जवाब है — आउटसाइड। गाय घर के बाहर खड़ी है।",
            opts=["inside", "top of", "outside"], ans=2)
    s.append(S("अब सोचो और बताओ।", h="Think and Answer", rows=[["emoji:🤔"]], theme="sky"))
    s += QA("Where do you put your shoes?", [["cap:👟:shoes", "gap", "cap:🚪:room"]],
            "आप अपने जूते कहाँ रखते हो — कमरे के अंदर या कमरे के बाहर?",
            "जूते हम कमरे के बाहर उतारते हैं, ताकि कमरा साफ़ रहे। आउटसाइड द रूम।",
            opts=["Inside", "Outside"], ans=1, theme="sky")
    s += QA("Where do you throw the garbage?", [["cap:🍌:peel", "gap", "cap:🗑️:dustbin"]],
            "कूड़ा कहाँ डालते हैं — कूड़ेदान के अंदर या बाहर?",
            "कूड़ा हमेशा कूड़ेदान के अंदर डालते हैं। इनसाइड द डस्टबिन। सफ़ाई रखना अच्छी आदत है।",
            opts=["Inside", "Outside"], ans=0, theme="sky")
    s.append(S("खेल का समय! दो टीमें बनाओ। एक टीम सफ़ेद चॉक या लाल गेंद छिपाएगी, और जगह के शब्दों से इशारा देगी — "
               "जैसे, सफ़ेद चीज़ बोर्ड के पास और मेज़ के नीचे है। दूसरी टीम ढूँढेगी।",
               h="Let us Play — Find the Things", rows=[["pos:⚪:under:🪑"]], text="near the board, under the table",
               theme="sunny"))
    s.append(S("एक और खेल — गेंद फेंको! गेंद टोकरी के अंदर गई तो सब बोलेंगे — इन! बाहर गिरी तो बोलेंगे — आउट!",
               h="Let us Play — Throw the Ball", rows=[["pos:⚽:inside:🧺", "T:IN"], ["pos:⚽:outside:🧺", "T:OUT"]],
               theme="sunny"))
    s.append(S("अब करके देखो — लेट अस डू।", h="Let us Do", rows=[["emoji:✏️"]], theme="leaf"))
    s += QA("A. Tick the things which are inside.", [["pos:🌼:inside:🧺", "pos:👧:inside:🚗"]],
            "इनमें से कौन सी चीज़ें अंदर हैं?",
            "फूल टोकरी के अंदर हैं, और बच्ची कार के अंदर बैठी है। दोनों पर टिक लगेगा।",
            arows=[["pos:🌼:inside:🧺", "tick", "pos:👧:inside:🚗", "tick"]])
    s += QA("B. Tick the things which are outside.", [["pos:🐻:outside:⛺", "pos:🦆:outside:📦"]],
            "इनमें से कौन सी चीज़ें बाहर हैं?",
            "भालू गुफ़ा जैसे तंबू के बाहर है, और बत्तख डिब्बे के बाहर है। दोनों पर टिक।",
            arows=[["pos:🐻:outside:⛺", "tick", "pos:🦆:outside:📦", "tick"]])
    s += QA("C. i. A boy is sitting ___ the tree.", [["pos:👦:under:🌳"]],
            "लड़का पेड़ के ऑन बैठा है या अंडर?",
            "लड़का पेड़ के नीचे बैठकर पढ़ रहा है — अंडर द ट्री।", opts=["on", "under"], ans=1)
    s += QA("C. ii. Birds are ___ the tree.", [["pos:🐦:on:🌳"]],
            "चिड़ियाँ पेड़ के ऑन हैं या अंडर?",
            "चिड़ियाँ पेड़ की डाल पर बैठी हैं — ऑन द ट्री।", opts=["on", "under"], ans=0)
    s.append(S("डी — चेहरे में नाक के नीचे मुस्कान बनाओ, और आँखों के ऊपर भौंहें बनाओ। "
               "मुस्कान नाक के बिलो, और भौंहें आँखों के अबव।",
               h="D. Draw a smile below the nose, eyebrows above the eyes", rows=[["emoji:🙂"]], theme="sunny"))
    s.append(S("ई — हमारा राष्ट्रीय झंडा, तिरंगा। इसमें तीन रंग हैं — केसरिया, सफ़ेद और हरा। बीच में नीला अशोक चक्र है।",
               h="E. Our National Flag — tiranga", rows=[["flag"]], theme="sky"))
    flag = [["flag"]]
    s += QA("i. Which colour is at the top of the tiranga?", flag, "तिरंगे में सबसे ऊपर कौन सा रंग है?",
            "सबसे ऊपर केसरिया रंग है — सैफ़रन।", opts=["white", "saffron", "green"], ans=1, theme="sky")
    s += QA("ii. Which colour is below the white colour?", flag, "सफ़ेद रंग के नीचे कौन सा रंग है?",
            "सफ़ेद के नीचे हरा रंग है — ग्रीन।", opts=["pink", "saffron", "green"], ans=2, theme="sky")
    s += QA("iii. Which colour is above the green colour?", flag, "हरे रंग के ऊपर कौन सा रंग है?",
            "हरे के ऊपर सफ़ेद रंग है — व्हाइट।", opts=["white", "saffron", "yellow"], ans=0, theme="sky")
    s += QA("iv. Where is the ashoka chakra?", flag, "अशोक चक्र कहाँ है — कोने में, बीच में, या एक तरफ़?",
            "अशोक चक्र ठीक बीच में है — इन द मिडल।", opts=["on a corner", "in the middle", "on a side"], ans=1,
            theme="sky")
    # train
    tr = "white,blue,red,white,white"
    s.append(S("अब एक और कविता — छुक छुक चली हमारी रेल! इसमें दो नए शब्द हैं — बिफ़ोर, यानी पहले; और आफ़्टर, यानी बाद में। "
               "इंजन सबसे आगे है, उसके बाद डिब्बे आते हैं।",
               h="Chhuk Chhuk goes our Train!", rows=[[f"train:{tr}"], ["T:before", "T:after"]], theme="sunny"))
    s += QA("A. How many bogies are there after the engine?", [[f"train:{tr}"]],
            "इंजन के बाद कितने डिब्बे हैं? गिनो।",
            "एक, दो, तीन, चार, पाँच। इंजन के बाद पाँच डिब्बे हैं।", arows=[[f"train:{tr}"], ["box:5"]])
    s += QA("B. How many bogies are there before the red bogie?", [[f"train:{tr}"]],
            "लाल डिब्बे से पहले कितने डिब्बे हैं?",
            "लाल डिब्बे से पहले — सफ़ेद और नीला — दो डिब्बे हैं।", arows=[[f"train:{tr}"], ["box:2"]])
    s.append(S("सी — लाल डिब्बे के बाद वाले डिब्बों में नारंगी रंग भरो। डी — लाल डिब्बे से पहले वाले डिब्बों में नीला रंग भरो। "
               "देखो, ऐसी बनेगी हमारी रेल।",
               h="C, D. Colour the bogies", rows=[["train:blue,blue,red,orange,orange"]],
               text="before red: blue     after red: orange", theme="sunny"))
    s.append(S("खेल — सब बच्चे एक-दूसरे के कंधे पकड़कर रेल बनाओ। हर बच्चा बताएगा कि उससे पहले कौन है और बाद में कौन। "
               "जैसे — मुझसे पहले कोई नहीं, और मीरा मेरे बाद है।",
               h="Let us Play", rows=[["🧒*5"]], text="No one is before me and Meera is after me.", theme="sky"))
    # sorting
    s.append(S("सुवाली और रोहित चीज़ों के समूह बना रहे हैं। सुवाली ने सारे कंकड़ एक साथ रखे। "
               "रोहित ने पत्तियाँ एक समूह में और चॉक के टुकड़े दूसरे समूह में रखे। एक जैसी चीज़ों को साथ रखना — इसे छाँटना कहते हैं।",
               h="Making groups", rows=[["🪨*5", "gap", "🍃*5", "gap", "⚪*4"]], theme="leaf"))
    s += QA("Why did Suwali make such groups?", [["🔵*5", "gap", "🔴*4", "gap", "🟢*3"]],
            "सुवाली ने बटनों के तीन समूह बनाए। उसने ऐसे समूह क्यों बनाए?",
            "सुवाली ने बटनों को रंग के हिसाब से छाँटा — नीले बटन एक साथ, लाल एक साथ, और हरे एक साथ।",
            text="by colour")
    s.append(S("बटनों को और तरीक़ों से भी छाँट सकते हैं — आकार से, जैसे गोल और चौकोर; नाप से, जैसे बड़े और छोटे; "
               "या छेदों की गिनती से, दो छेद वाले और चार छेद वाले।",
               h="Sort in other ways", rows=[["shape:circle:#3498db", "shape:circle:#e74c3c", "gap",
                                              "shape:square:#2ecc71", "shape:square:#f1c40f"]],
               text="by shape • by size • by holes", theme="leaf"))
    s.append(S("घर का काम — अपने कमरे या कक्षा की अलमारी सजाओ। दो चीज़ें नीचे के खाने में रखो, एक चीज़ ऊपर के खाने में। "
               "और बताओ कौन सी चीज़ किसके ऊपर, नीचे, अंदर या बाहर है।",
               h="Project Work", rows=[["emoji:🗄️"]], theme="sky"))
    return chapter(1, "Finding the Furry Cat!", "फ़री कैट को ढूँढो", s, "What is Long, What is Round?",
                   "जगह बताने वाले शब्द — ऊपर, नीचे, अंदर, बाहर, पहले और बाद में")


CHAPTERS = {1: ch1}


def write(n, data):
    folder = f"chapters/maths1-ch{n:02d}"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "chapter.yaml"), "w", encoding="utf-8") as f:
        f.write("# Generated by scripts/make_maths1.py — edit that script, not this file.\n")
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False, width=1000)
    chars = sum(len(x.get("narration", "")) for x in data["slides"])
    pauses = sum(float(x.get("pause", 1)) for x in data["slides"])
    est = (chars / 8.2 + pauses + 0.5 * len(data["slides"])) / float(data.get("speed", 1))
    print(f"{folder}: {len(data['slides'])} slides, ~{est / 60:.1f} min")


if __name__ == "__main__":
    import sys
    want = [int(a) for a in sys.argv[1:]] or sorted(CHAPTERS)
    for n in want:
        write(n, CHAPTERS[n]())
