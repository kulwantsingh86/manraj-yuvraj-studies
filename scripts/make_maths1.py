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


# ---------------------------------------------------------------- chapter 2
def ch2():
    s = []
    s.append(S("विद्या दीदी ने सब बच्चों को गोल घेरे में बिठाया और एक खेल खिलाया — क्या लंबा है? क्या गोल है? चारों ओर देखो! "
               "एक बच्चे ने कहा — मेरा पेंसिल बॉक्स लंबा है और मेरी गेंद गोल है। दूसरे ने कहा — मेरी टाँगें लंबी हैं और मेरा चेहरा गोल है।",
               h="Look Around! — What is long? What is round?", rows=[["cap:✏️:long", "gap", "cap:⚽:round"]], theme="sky"))
    s.append(S("गोल चीज़ें जैसे — गेंद, घड़ी, सिक्का, संतरा। इंग्लिश में गोल को कहते हैं राउंड।",
               h="Round things — गोल", rows=[["cap:⚽:ball", "cap:🕐:clock", "cap:🪙:coin", "cap:🍊:orange"]], theme="sunny"))
    s.append(S("लंबी चीज़ें जैसे — पेंसिल, छाता, स्केल, झाड़ू। इंग्लिश में लंबे को कहते हैं लॉन्ग।",
               h="Long things — लंबा", rows=[["cap:✏️:pencil", "cap:☂️:umbrella", "cap:📏:scale", "cap:🧹:broom"]],
               theme="leaf"))
    s += QA("A. Draw round objects in ○ and long objects in ▭.",
            [["⚽*1", "✏️*1", "🕐*1", "☂️*1", "🪙*1", "📏*1"]],
            "थिंक एंड डू — इन चीज़ों को दो समूहों में बाँटो। कौन सी गोल हैं और कौन सी लंबी?",
            "गोल चीज़ें — गेंद, घड़ी और सिक्का। लंबी चीज़ें — पेंसिल, छाता और स्केल।",
            arows=[["shape:circle:#fdebd0", "⚽*1", "🕐*1", "🪙*1"], ["shape:rect:#d6eaf8", "✏️*1", "☂️*1", "📏*1"]],
            theme="sky")
    s.append(S("अब कुछ आकार पहचानो। गेंद जैसा गोला — स्फ़ीयर। ढोलक और गिलास जैसा — सिलिंडर, यानी बेलन। "
               "डिब्बे जैसा — क्यूबॉइड। जोकर की टोपी जैसा — कोन, यानी शंकु।",
               h="Shapes around us", rows=[["shape:sphere:#e74c3c", "shape:cylinder:#3498db", "shape:cube:#f39c12",
                                            "shape:cone:#9b59b6"], ["t:sphere", "t:cylinder", "t:cuboid", "t:cone"]],
               theme="sunny"))
    s += QA("B. Match the objects which are similar in shape.",
            [["cap:🥁:drum", "cap:⚽:football", "cap:📦:box", "cap:#cone/#e91e63:party cap"]],
            "एक जैसे आकार वाली चीज़ों को मिलाओ। ढोलक, फ़ुटबॉल, डिब्बा और टोपी — इनसे मिलती चीज़ें कौन सी हैं?",
            "ढोलक मिलेगा मोमबत्ती से — दोनों बेलन जैसे। फ़ुटबॉल मिलेगा रंगीन गेंद से — दोनों गोले। "
            "डिब्बा मिलेगा गिफ़्ट बॉक्स से। और टोपी मिलेगी कागज़ के कोन से।",
            arows=[["cap:🥁:drum", "=", "cap:🕯️:candle", "gap", "cap:⚽:football", "=", "cap:🏐:ball"],
                   ["cap:📦:box", "=", "cap:🎁:gift box", "gap", "cap:#cone/#e91e63:cap", "=", "cap:🍦:cone"]], theme="sky")
    s += QA("C. Tick the shape which is similar to a ball.", [["cap:🍉:watermelon", "cap:🧴:bottle", "cap:#rect/#f48fb1:eraser", "cap:🍦:cone"]],
            "गेंद जैसी चीज़ पर टिक लगाओ।", "तरबूज़ गेंद की तरह गोल है। सही जवाब — तरबूज़।",
            opts=["watermelon", "bottle", "eraser", "cone"], ans=0)
    s += QA("D. Tick the shape which is similar to a cap.", [["cap:🍦:cone", "cap:🕯️:candle", "cap:🍮:idli", "cap:📦:box"]],
            "जोकर वाली टोपी जैसी चीज़ पर टिक लगाओ।", "टोपी शंकु जैसी होती है — नीचे से चौड़ी और ऊपर नुकीली। सही जवाब — कोन।",
            opts=["cone", "candle", "idli", "box"], ans=0)
    s += QA("E. Tick the shape which is similar to a glass.", [["cap:⚽:ball", "cap:🧴:bottle", "cap:📦:box", "cap:🎒:bag"]],
            "गिलास जैसी चीज़ पर टिक लगाओ।", "गिलास बेलन जैसा होता है, और पानी की बोतल भी। सही जवाब — बोतल।",
            opts=["ball", "bottle", "box", "bag"], ans=1)
    s += QA("F. Tick the shape which is similar to a matchbox.", [["cap:🍮:idli", "cap:⚽:ball", "cap:#cube/#f48fb1:eraser box", "cap:🍦:cone"]],
            "माचिस की डिब्बी जैसी चीज़ पर टिक लगाओ।", "माचिस की डिब्बी जैसा है — रबड़ का डिब्बा। सही जवाब — इरेज़र बॉक्स।",
            opts=["idli", "ball", "eraser box", "cone"], ans=2)
    s.append(S("लेट अस डू — पुराने डिब्बों, किताबों, बोतलों और टोपी से घर, रोबोट, बस या मीनार बनाओ। "
               "देखो, कौन सा आकार किस काम आता है।",
               h="Let us Do — Make a robot!", rows=[["📦*3", "🧴*2", "🎉*1"]], theme="sunny"))
    s.append(S("एक कहानी — समझदार नानी। एक छोटा मेमना नानी के घर जा रहा था। रास्ते में भेड़िया मिला, उसे खाना चाहता था। "
               "मेमने ने कहा — अभी मत खाओ, पहले नानी के घर जाकर मोटा हो जाऊँ। भेड़िया मान गया।",
               h="Wise Grandmother", rows=[["🐑*1", "gap", "🐺*1"]], theme="leaf"))
    s.append(S("नानी ने तरकीब निकाली। उसने मेमने को ढोलक के अंदर बिठाया और ढोलक को ढलान पर लुढ़का दिया। "
               "ढोलक गोल था, इसलिए तेज़ी से लुढ़कता गया। भेड़िया पीछे भागा पर पकड़ नहीं पाया, और मेमना सही-सलामत घर पहुँच गया।",
               h="The dholak rolled!", rows=[["pos:🐑:inside:🥁", "→", "🏠*1"]], theme="leaf"))
    s.append(S("गोल चीज़ें लुढ़कती हैं — इसे कहते हैं रोल। चपटी चीज़ें फिसलती हैं — इसे कहते हैं स्लाइड। "
               "जैसे कैरम में स्ट्राइकर फिसलता है।",
               h="Roll and Slide", rows=[["cap:⚽:rolls", "gap", "cap:📕:slides"]], theme="sky"))
    s += QA("A. Write R for rolling objects and S for sliding objects.",
            [["cap:⚽:ball", "cap:🛞:wheel", "cap:📦:box", "cap:🛝:slide"]],
            "पार्क की तस्वीर में — कौन सी चीज़ लुढ़कती है, यानी आर, और कौन सी फिसलती है, यानी एस?",
            "गेंद और पहिया लुढ़कते हैं — आर। डिब्बा फिसलता है — एस। और फिसलपट्टी पर बच्चे फिसलते हैं — एस।",
            arows=[["cap:⚽:R", "cap:🛞:R", "cap:📦:S", "cap:🛝:S"]], theme="sky")
    table = [("⚽", "football", "rolls", "फ़ुटबॉल लुढ़कता है।"),
             ("#cube/#f48fb1", "eraser box", "slides", "रबड़ का डिब्बा फिसलता है।"),
             ("📕", "book", "slides", "किताब फिसलती है।"),
             ("🍎", "apple", "rolls", "सेब गोल है, लुढ़कता है।"),
             ("🧴", "bottle", "both", "बोतल लेटाओ तो लुढ़कती है, खड़ी करके धकेलो तो फिसलती है — दोनों।"),
             ("🥛", "glass", "both", "गिलास भी — लुढ़कता भी है और फिसलता भी है।"),
             ("🥄", "spoon", "slides", "चम्मच फिसलता है।"),
             ("🍦", "cone", "both", "कोन लुढ़कता भी है और फिसलता भी है।")]
    s.append(S("थिंक एंड डू — बताओ, ये चीज़ें लुढ़कती हैं, फिसलती हैं, या दोनों करती हैं?",
               h="Rolls, slides or both?", rows=[[f"cap:{e}:{n}" for e, n, *_ in table[:4]],
                                                 [f"cap:{e}:{n}" for e, n, *_ in table[4:]]], theme="leaf"))
    for i in range(0, len(table), 2):
        pair = table[i:i + 2]
        s += QA("Rolls, slides or both?", [[f"cap:{e}:{n}" for e, n, *_ in pair]],
                "इन दोनों के बारे में बताओ।", " ".join(x[3] for x in pair),
                arows=[sum([[f"cap:{e}:{n}", f"T:{r}", "gap"] for e, n, r, _ in pair], [])[:-1]], think=2.5)
    s.append(S("प्रोजेक्ट — पुराने जूतों के डिब्बे से कठपुतली बनाओ। अलग-अलग चीज़ों से मीनार बनाओ — कौन से आकार से मीनार ऊँची "
               "और मज़बूत बनती है? मिट्टी से अलग-अलग आकार बनाओ।",
               h="Project Work", rows=[["📦*2", "🧱*3"]], theme="sunny"))
    return chapter(2, "What is Long, What is Round?", "क्या लंबा है, क्या गोल है?", s, "Mango Treat",
                   "लंबी और गोल चीज़ें, आकार, और लुढ़कना-फिसलना")


# ---------------------------------------------------------------- chapter 3
NUM_HI = {0: "शून्य", 1: "एक", 2: "दो", 3: "तीन", 4: "चार", 5: "पाँच", 6: "छह", 7: "सात", 8: "आठ", 9: "नौ", 10: "दस"}
NUM_EN = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine", 0: "Zero",
          10: "Ten"}


def hands(n):
    """Fingers for n (1-10) as one or two hands."""
    return [f"hand:{n}"] if n <= 5 else ["hand:5", f"hand:{n - 5}"]


def ch3():
    s = []
    s.append(S("पढ़ते हैं एक मज़ेदार कहानी — मैंगो ट्रीट, यानी आम की दावत। पेड़ से धप! एक आम गिरा। "
               "एक गिलहरी उसे खाने लगी। अभी एक ही जानवर आम खा रहा है।",
               h="Let us Read — Mango Treat", rows=[["🥭*1"], ["🐿️*1", "n:1"]], theme="sunny"))
    birds = ["🐦‍⬛", "🐦", "🦜", "🐦", "🕊️", "🐦‍⬛", "🦜", "🐦"]
    for k in range(2, 10):
        group = ["🐿️*1"] + [f"{b}*1" for b in birds[:k - 1]]
        s.append(S(f"एक चिड़िया और आ गई। अब {NUM_HI[k]} मिलकर आम खा रहे हैं।" if k < 9 else
                   "एक और चिड़िया आई। अब नौ पक्षी और जानवर मिलकर आम खा गए!",
                   h=f"One more bird joins. Now {k}", rows=[group, [f"n:{k}"]], theme=THEMES[k % 3], pause=0.8))
    s += QA("Let us Talk", [["🥭*1"]],
            "बताओ — शुरू में कितने आम खा रहे थे? हर बार कितने और आए? और आख़िर में कितनों ने आम खाया?",
            "शुरू में एक — गिलहरी। हर बार एक और आया। आख़िर में नौ ने आम खाया।",
            arows=[["t:beginning", "box:1", "t:each time", "box:1 more", "t:end", "box:9"]], theme="sky")
    s.append(S("एक से एक ज़्यादा दो। दो से एक ज़्यादा तीन। ऐसे ही — चार, पाँच, छह, सात, आठ, नौ। हर अगली संख्या एक ज़्यादा है।",
               h="1 more than 1 is 2 ...", rows=[["strip:1-9:1:8"]], theme="sky"))
    # birds and fingers
    s.append(S("चिड़ियों की गिनती को उँगलियों से मिलाओ।", h="Match the number of birds with fingers",
               rows=[["🐦*4", "gap", "hand:4"]], theme="leaf"))
    for n in (4, 6, 8):
        s += QA("Match the number of birds with the number of fingers", [[f"🐦*{n}"], ["T:?"]],
                "डाल पर कितनी चिड़ियाँ हैं? कितनी उँगलियाँ दिखाओगे?",
                f"गिनो — {NUM_HI[n]} चिड़ियाँ। तो {NUM_HI[n]} उँगलियाँ।" + (" एक हाथ की पाँच, और दूसरे हाथ की बाक़ी।" if n > 5 else ""),
                arows=[[f"🐦*{n}"], hands(n) + ["=", f"n:{n}"]], think=2.5)
    for n, a, b in ((6, 4, 2), (3, 3, 0), (7, 4, 3)):
        rows = [[f"hand:{a}"] + ([f"hand:{b}"] if b else []), ["dots:3", "dots:6", "dots:7"]]
        s += QA("Match the fingers with the correct number of dots", rows,
                "इतनी उँगलियाँ — कितने बिंदुओं से मिलेंगी?",
                f"{NUM_HI[a]}" + (f" और {NUM_HI[b]} मिलकर {NUM_HI[n]}" if b else "") + f" — तो {NUM_HI[n]} बिंदु।",
                arows=[[f"hand:{a}"] + ([f"hand:{b}"] if b else []) + ["=", f"dots:{n}"]], think=2.5)
    s.append(S("उँगलियों का खेल — दोस्त को तीन उँगलियाँ दिखाओ। दोस्त भी तीन उँगलियाँ दिखाएगा, पर दूसरे तरीक़े से। "
               "एक हाथ से चार उँगलियाँ कितने तरीक़ों से दिखा सकते हो? सोचो!",
               h="Let us Play — Mime with Fingers", rows=[["hand:3", "=", "hand:2", "hand:1"]], theme="sunny"))
    s.append(S("बाहर खेलें — सब हाथ पकड़कर गोल घूमो और गाना गाओ। एक बच्चा ताली बजाकर बोलेगा — चार! "
               "सब चार-चार के समूह बनाओ। जो बच जाएँ, वो गिनेंगे कि हर समूह में कितने हैं।",
               h="Let us Play Outside", rows=[["🧒*4", "gap", "🧒*4", "gap", "🧒*4"]], theme="sunny"))
    # Drawing day
    s.append(S("माय ड्रॉइंग डे — इकतीस अक्टूबर, एकता दिवस पर बच्चों के लिए ड्रॉइंग हुई। "
               "हर बच्चे को चीज़ें देनी हैं। देखो — कौन सी चीज़ बच्चों से ज़्यादा है, कम है, या बराबर।",
               h="My Drawing Day (Ekta Diwas)", rows=[["🧒*4"]], theme="sky"))
    for emo, name, n, ans, say in (("📋", "boards", 4, 2, "चार बोर्ड, चार बच्चे — बराबर। सेम।"),
                                    ("📜", "sheets", 3, 1, "तीन शीट, चार बच्चे — शीट कम हैं। एक बच्चे को नहीं मिलेगी।"),
                                    ("🖍️", "crayons", 6, 0, "छह क्रेयॉन, चार बच्चे — क्रेयॉन ज़्यादा हैं।"),
                                    ("✏️", "pencils", 4, 2, "चार पेंसिल, चार बच्चे — बराबर।")):
        s += QA(f"{name}: more, less or same as the children?", [["🧒*4"], [f"{emo}*{n}"]],
                f"{name} — बच्चों से ज़्यादा हैं, कम हैं, या बराबर?", say + " हर बच्चे से एक चीज़ को लाइन से मिलाकर देखो।",
                opts=["more", "less", "same"], ans=ans, think=2.5)
    s.append(S("लेट अस डू।", h="Let us Do", rows=[["emoji:✏️"]], theme="leaf"))
    s += QA("A. Tick the one which is more in number.", [["🍎*6", "gap", "🍌*7"]],
            "किसकी संख्या ज़्यादा है — सेब या केले?", "छह सेब और सात केले। सात ज़्यादा है, तो केले ज़्यादा हैं।",
            opts=["apples", "bananas"], ans=1)
    s += QA("B. Tick the one which is less in number.", [["🫓*10", "gap", "🫓*4"]],
            "कहाँ रोटियाँ कम हैं — बड़ी ढेरी में या प्लेट में?", "ढेरी में दस रोटियाँ, प्लेट में चार। प्लेट वाली कम हैं।",
            opts=["stack", "plate"], ans=1)
    s += QA("C. Tick the one which is less in number.", [["🧒*4", "gap", "⚽*7"]],
            "कौन कम हैं — बच्चे या गेंदें?", "चार बच्चे और सात गेंदें। बच्चे कम हैं।", opts=["children", "balls"], ans=0)
    s.append(S("उँगलियों का खेल — दोस्त चार उँगलियाँ दिखाए, तो तुम चार से कम दिखाओ, जैसे तीन। फिर ज़्यादा दिखाओ, जैसे पाँच।",
               h="Let us Play — Finger Game", rows=[["hand:4", "t:less →", "hand:3", "t:more →", "hand:5"]],
               theme="sunny"))
    # numbers 1-9
    objs = {1: "⛵", 2: "🦢", 3: "🐟", 4: "🪷", 5: "🎈", 6: "🎪", 7: "⭐", 8: "🌸", 9: "🪁"}
    s.append(S("अब संख्याएँ लिखना सीखें — नंबर्स वन, टू, थ्री... गो! तस्वीर में चीज़ें गिनो और संख्या लिखो।",
               h="Numbers 1, 2, 3... Go!", rows=[["seq:1,2,3,4,5,6,7,8,9"]], theme="sky"))
    for n in range(1, 10):
        extra = " रात में आसमान में सात तारों का समूह दिखता है — इसे सप्तऋषि कहते हैं।" if n == 7 else ""
        s.append(S(f"{NUM_HI[n]} — {NUM_EN[n]}। {NUM_HI[n]} उँगलियाँ, {NUM_HI[n]} चीज़ें। उँगली से हवा में {n} लिखो।{extra}",
                   h=f"{n}  {NUM_EN[n]}", rows=[[f"n:{n}"] + hands(n), [f"{objs[n]}*{n}"]], theme=THEMES[n % 3], pause=1.0))
    s += QA("Count and Match", [["🪷*7"], ["🐘*5"], ["🏠*3"], ["seq:3,7,5"]],
            "गिनो और सही संख्या से मिलाओ — कमल, हाथी और घर।",
            "कमल सात हैं — सात से मिलाओ। हाथी पाँच हैं — पाँच से। घर तीन हैं — तीन से।",
            arows=[["🪷*7", "=", "n:7"], ["🐘*5", "=", "n:5"], ["🏠*3", "=", "n:3"]], theme="sky")
    s += QA("Count and Colour", [["t:A. 8 stars", "☆*10"]] if False else [["t:Colour 8 stars"], ["⭐*10"]],
            "दस तारे हैं। इनमें से आठ में रंग भरना है। कितने ख़ाली रहेंगे?",
            "आठ तारों में रंग भरो — एक, दो, तीन, चार, पाँच, छह, सात, आठ। दो ख़ाली रहेंगे। ऐसे ही पाँच फूल और छह गेंदों में रंग भरो।",
            arows=[["⭐*8", "⚪*2"], ["🌸*5", "gap", "⚽*6"]], theme="sunny")
    s += QA("Join the numbers in order", [["seq:7,1,3,4,2,9,8,5,6"]],
            "एक से नौ तक क्रम से रास्ता बनाओ। पहले एक, फिर दो...",
            "सही क्रम है — एक, दो, तीन, चार, पाँच, छह, सात, आठ, नौ।", arows=[["seq:1,2,3,4,5,6,7,8,9"]])
    s += QA("B. A naughty monkey shuffled the number cards.", [["🐒*1"], ["seq:2,8,3,5,6"]],
            "शरारती बंदर ने कार्ड मिला दिए — दो, आठ, तीन, पाँच, छह। इन्हें सबसे छोटी से सबसे बड़ी संख्या के क्रम में लगाओ।",
            "सबसे छोटी दो, फिर तीन, फिर पाँच, फिर छह, और सबसे बड़ी आठ।", arows=[["🐒*1"], ["seq:2,3,5,6,8"]])
    for given, ans in (("_,5,6,_,8", "4,5,6,7,8"), ("_,2,_,4,5", "1,2,3,4,5"), ("5,_,_,_,9", "5,6,7,8,9"),
                       ("3,_,_,6,_", "3,4,5,6,7")):
        s += QA("C. The cat walked over the worksheet. Write the missing numbers.", [["🐈*1"], [f"seq:{given}"]],
                "बिल्ली के पंजों के नीचे कौन सी संख्याएँ छिपी हैं?", "क्रम से गिनो — " + ", ".join(NUM_HI[int(x)] for x in ans.split(",")) + "।",
                arows=[[f"seq:{ans}"]], think=2.5)
    s += QA("Colour the biggest number", [["seq:3,9,8,4"]], "तीन, नौ, आठ, चार — इनमें सबसे बड़ी संख्या कौन सी है?",
            "सबसे बड़ी संख्या है नौ।", arows=[["seq:3,9,8,4"], ["box:9"]])
    s += QA("A. How many yellow boxes are there?", [["🟨*8", "🟦*7"]], "पीले डिब्बे कितने हैं? गिनो।",
            "पीले डिब्बे आठ हैं।", arows=[["🟨*8"], ["box:8"]])
    s += QA("B. How many jamuns? C. How many sheep?", [["🫐*8", "gap", "🐑*8"]], "जामुन कितने हैं? और भेड़ें कितनी हैं?",
            "जामुन आठ हैं, और भेड़ें भी आठ हैं।", arows=[["🫐*8", "=", "box:8"], ["🐑*8", "=", "box:8"]])
    s.append(S("डी — कोई भी चार फल बनाओ। जैसे — सेब, केला, संतरा, अंगूर।", h="D. Draw any 4 fruits",
               rows=[["🍎*1", "🍌*1", "🍊*1", "🍇*1", "=", "n:4"]], theme="sunny"))
    s += QA("E. Which two groups together have 8 fruits?", [["🍎*2", "gap", "🍌*4", "gap", "🍐*6"]],
            "कौन से दो समूह मिलकर आठ फल बनाते हैं?", "दो सेब और छह अमरूद — दो और छह मिलकर आठ।",
            arows=[["🍎*2", "+", "🍐*6", "=", "n:8"]])
    s += QA("F. Which two groups together have 7 umbrellas?", [["☂️*3", "gap", "☂️*3", "gap", "☂️*4"]],
            "कौन से दो समूह मिलकर सात छाते बनाते हैं?", "तीन और चार मिलकर सात — पहला और आख़िरी समूह।",
            arows=[["☂️*3", "+", "☂️*4", "=", "n:7"]])
    s += QA("G. Which are less in number? Cups or Spoons?", [["☕*7"], ["🥄*6"]], "कप कम हैं या चम्मच?",
            "सात कप और छह चम्मच। चम्मच कम हैं।", opts=["cups", "spoons"], ans=1)
    s.append(S("प्रोजेक्ट — रंगीन कागज़ से एक से नौ तक नंबर कार्ड बनाओ, और हर कार्ड पर उतनी चीज़ें चिपकाओ या बनाओ।",
               h="Project Work", rows=[["seq:1,2,3,4,5,6,7,8,9"]], theme="sunny"))
    return chapter(3, "Mango Treat", "आम की दावत", s, "Making 10", "एक से नौ तक संख्याएँ, गिनती, ज़्यादा और कम")


# ---------------------------------------------------------------- chapter 4
def ch4():
    s = []
    s.append(S("क्या आपने लेडीबग देखा है? उसकी पीठ पर बिंदु होते हैं। आज बिना एक-एक गिने, देखते ही बताना सीखेंगे कि कितने बिंदु हैं। "
               "इसे कहते हैं — झट से पहचानना।", h="Dotty Bug and her Designs", rows=[["emoji:🐞"]], theme="sunny"))
    for a, b in ((4, 5), (6, 3)):
        s += QA("A. Write the number of dots on each bug.", [["🐞*1", f"dots:{a}", "gap", "🐞*1", f"dots:{b}"]],
                "हर कीड़े पर कितने बिंदु हैं? झट से बताओ।", f"पहले पर {NUM_HI[a]} बिंदु, दूसरे पर {NUM_HI[b]} बिंदु।",
                arows=[[f"dots:{a}", "=", f"n:{a}", "gap", f"dots:{b}", "=", f"n:{b}"]], think=2.5)
    s.append(S("बी — इमली के बीज, कंकड़, बटन या बिंदियों से बिंदु-डिज़ाइन बनाओ, और बताओ हर डिज़ाइन में कितने हैं।",
               h="B. Make dot designs", rows=[["dots:4", "gap", "dots:6", "gap", "dice:5"]], theme="sky"))
    s += QA("C. Identify the numbers formed by the red bindis.", [["dots:5", "gap", "dots:3", "gap", "dots:4"]],
            "लाल बिंदियों से कौन-कौन सी संख्याएँ बनी हैं?", "पाँच, तीन और चार।",
            arows=[["dots:5", "=", "n:5", "gap", "dots:3", "=", "n:3", "gap", "dots:4", "=", "n:4"]])
    s.append(S("खेल — पासा फेंको और उतने ही बिंदुओं वाले ख़ाने में अपना रंग भरो। बारी-बारी खेलो। "
               "जिसके ज़्यादा ख़ाने रंगे होंगे, वो जीतेगा।", h="D. Let us Play — Dice", rows=[["dice:1", "dice:2", "dice:3",
                                                                                                 "dice:4", "dice:5", "dice:6"]],
               theme="sunny"))
    # Vanishing buttons -> zero
    for k, say in ((4, "गोला बंदर अपनी चार बटनों वाली पसंदीदा कमीज़ पहनकर बाग़ में गया, और बहुत सारे केले खा गया।"),
                   (3, "पेट फूल गया और एक बटन टूटकर लुढ़क गया। अब तीन बटन बचे।"),
                   (2, "फिर भी केले खाना नहीं छोड़ा — एक और बटन गया। अब दो बटन।"),
                   (1, "एक और गया — अब सिर्फ़ एक बटन।"),
                   (0, "और आख़िर में आख़िरी बटन भी चला गया! अब कमीज़ पर एक भी बटन नहीं — यानी शून्य, ज़ीरो। "
                       "कुछ भी न होने को शून्य कहते हैं। ज़्यादा खाना अच्छा नहीं होता!")):
        s.append(S(say, h=f"Vanishing Buttons — {k} {NUM_EN[k]}", rows=[["🐒*1", "gap"] + ([f"🔘*{k}"] if k else []) + ["=", f"n:{k}"]],
                   theme=THEMES[k % 3]))
    for a, b in ((3, 2), (1, 0)):
        rows = [["🌿*1", f"🐦*{a}", "gap", "🌿*1"] + ([f"🐦*{b}"] if b else ["t:(none)"])]
        s += QA("Write the number of birds sitting on the branch.", rows, "दोनों डालों पर कितनी-कितनी चिड़ियाँ बैठी हैं?",
                f"पहली डाल पर {NUM_HI[a]}, दूसरी पर " + (f"{NUM_HI[b]}।" if b else "एक भी नहीं — शून्य।"),
                arows=rows + [[f"box:{a}", "gap", f"box:{b}"]], think=2.0)
    s.append(S("शून्य ऐसे लिखते हैं — ऊपर से शुरू करके एक गोल अंडा बनाओ। ज़ीरो।", h="Write 0", rows=[["n:0", "n:0", "n:0"]],
               theme="sky"))
    s += QA("Think and Tell", [["🌙*1", "gap", "☀️*1"]], "रात में कितने सूरज दिखते हैं? और दोपहर में कितने चाँद?",
            "रात में शून्य सूरज, और दोपहर में आमतौर पर शून्य चाँद। जहाँ कुछ नहीं है, वहाँ गिनती है — शून्य।",
            arows=[["🌙*1", "t:suns", "box:0"]], theme="sky")
    # Ten
    s.append(S("दसवाँ जन्मदिन! आस्था कहती है — मैं नौ साल की हूँ, एक साल और बाद दस की हो जाऊँगी। तो नौ और एक मिलकर दस।",
               h="Tenth Birthday", rows=[["hand:5", "hand:4", "+", "hand:1"], ["n:9", "+", "n:1", "=", "n:10"]], theme="sunny"))
    s += QA("She has lighted ___ diyas on her birthday.", [["🪔*10"]], "आस्था ने कितने दीये जलाए? गिनो।",
            "एक से दस तक गिनो — दस दीये।", arows=[["🪔*10", "=", "box:10"]], theme="sunny")
    s.append(S("तस्वीर की हर चीज़ गिनो — मोती दस, लड्डू दस, क्रेयॉन दस, केले दस, और पत्तियाँ भी दस।",
               h="Count and write the number of objects", rows=[["🟣*10", "gap", "🍪*10"], ["🖍️*10", "gap", "🍌*10"]],
               theme="leaf"))
    for have in (6, 2):
        s += QA("A. Count and draw beads to make a string of 10 beads.", [[f"beads:{have}:{have}"]],
                "धागे में कितने मोती हैं? दस बनाने के लिए कितने और चाहिए?",
                f"{NUM_HI[have]} मोती हैं। {NUM_HI[have]} के बाद गिनते जाओ, दस तक — {NUM_HI[10 - have]} और मोती चाहिए।",
                arows=[[f"beads:10:{have}"], [f"n:{have}", "+", f"box:{10 - have}", "=", "n:10"]], think=2.5)
    for have in (3, 6):
        s += QA("B. Draw buttons to make a ten frame of buttons.", [[f"frame:{have}"]],
                "टेन फ़्रेम में दस ख़ाने हैं। कितने बटन हैं, और कितने और बनाने हैं?",
                f"{NUM_HI[have]} बटन हैं, {NUM_HI[10 - have]} ख़ाने ख़ाली हैं — तो {NUM_HI[10 - have]} बटन और।",
                arows=[["frame:10"], [f"n:{have}", "+", f"box:{10 - have}", "=", "n:10"]], think=2.5)
    s.append(S("हैंडी फ़ाइव — पाँच बीज हैं, बीच में एक डंडी रखी है। डंडी के दोनों ओर कितने बीज हैं, लिखो।",
               h="The Handy Five and Ten", rows=[["🌰*1", "bar:", "🌰*4"]], theme="sky"))
    split = [[f"🌰*{a}", "bar:"] + ([f"🌰*{5 - a}"] if 5 - a else []) for a in (1, 2, 3, 4, 5)]
    s += QA("Write the number pairs separated by the stick.", split, "हर पंक्ति में डंडी के दोनों ओर कितने बीज हैं?",
            "एक और चार, दो और तीन, तीन और दो, चार और एक, पाँच और शून्य। हर जोड़ी मिलकर पाँच।",
            arows=[r + [f"box:{a} and {5 - a}"] for r, a in zip(split, (1, 2, 3, 4, 5))], theme="sky")
    s.append(S("खेल — तीन उँगलियाँ दिखाओ। दोस्त कितनी उँगलियाँ दिखाए कि पाँच हो जाएँ? दो!", h="Let us Play",
               rows=[["hand:3", "+", "hand:2", "=", "n:5"]], theme="sunny"))
    s.append(S("दस के जोड़े — दोनों हाथों से खेलो। एक बच्चा कुछ उँगलियाँ दिखाए, दूसरा उतनी दिखाए जितनी मुड़ी हुई हैं। "
               "दोनों मिलकर हमेशा दस।", h="Number Pairs of 10", rows=[["hand:5", "hand:5", "=", "n:10"]], theme="leaf"))
    for grp in ((1, 2), (3, 4, 5)):
        s += QA("Number pairs of 10", [hands(a) + ["+", "T:?", "=", "n:10"] for a in grp],
                "हर पंक्ति में — कितनी और उँगलियाँ मिलाएँ कि दस हो जाएँ?",
                " ".join(f"{NUM_HI[a]} और {NUM_HI[10 - a]} दस।" for a in grp),
                arows=[[f"n:{a}", "+", f"box:{10 - a}", "=", "n:10"] for a in grp], think=2.5, theme="leaf")
    s.append(S("कार्ड खेल — शून्य से दस तक के कार्ड उल्टे रखो। दो कार्ड उठाओ — अगर दोनों मिलकर दस बनें, तो कार्ड तुम्हारे!",
               h="Let us Play a Card Game", rows=[["seq:3,7", "gap", "seq:6,4", "gap", "seq:10,0"]], theme="sunny"))
    # 11 - 20
    s.append(S("बीस तक गिनती। नागपुर की सिमरन अपने पापा के साथ संतरे पैक कर रही है। एक डिब्बे में दस संतरे आते हैं।",
               h="Counting up to 20", rows=[["📦*1", "t:= 10 oranges", "🍊*10"]], theme="sky"))
    names = ["", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen",
             "Twenty"]
    hin = ["", "ग्यारह", "बारह", "तेरह", "चौदह", "पंद्रह", "सोलह", "सत्रह", "अठारह", "उन्नीस", "बीस"]
    for k0 in (1, 3, 5, 7, 9):
        ks = (k0, k0 + 1)
        s.append(S(" ".join(f"दस और {NUM_HI[k]} — {hin[k]}।" for k in ks), h=" • ".join(f"{10 + k} {names[k]}" for k in ks),
                   rows=[["cap:📦:10", "+", f"🍊*{k}", "=", f"n:{10 + k}"] for k in ks], theme=THEMES[k0 % 3], pause=0.8))
    s.append(S("ग्यारह से बीस तक लिखो — ग्यारह, बारह, तेरह, चौदह, पंद्रह, सोलह, सत्रह, अठारह, उन्नीस, बीस।",
               h="Write the numbers 11–20", rows=[["seq:11,12,13,14,15,16,17,18,19,20"]], theme="sky"))
    s += QA("A. Count and write the answers.", [["bundle:1", "stick:8"]], "एक गट्ठर में दस डंडियाँ हैं, और कुछ अलग। कुल कितनी?",
            "दस का गट्ठर और आठ अलग — दस और आठ, अठारह।", arows=[["bundle:1", "stick:8", "=", "box:18"]])
    s += QA("A. Count and write the answers.", [["🍃*13"]], "पत्तियाँ कितनी हैं? पहले दस का समूह बनाओ।",
            "दस और तीन — तेरह पत्तियाँ।", arows=[["🍃*13", "=", "box:13"]])
    for n in (14, 19):
        s += QA("B. Colour the ten frames to show the number.", [[f"n:{n}"], ["frame:0"]],
                f"{n} दिखाने के लिए कितने ख़ाने भरोगे?",
                f"पहला टेन फ़्रेम पूरा — दस, और दूसरे में {NUM_HI[n - 10]}। दस और {NUM_HI[n - 10]}, {n}।",
                arows=[[f"n:{n}"], [f"frame:{n}"]], think=2.0)
    s += QA("C. Write down the numbers in sequence.", [["seq:1,_,3,_"], ["seq:8,_,6,_"], ["seq:9,_,_,12"],
                                                         ["seq:_,15,_,_"], ["seq:_,_,_,20"]],
            "ख़ाने साँप की तरह चलते हैं — एक पंक्ति दाएँ, अगली बाएँ। ख़ाली ख़ाने भरो।",
            "एक से बीस तक क्रम से — पहली पंक्ति एक, दो, तीन, चार। फिर उलटे — आठ, सात, छह, पाँच। फिर नौ से बारह। "
            "फिर सोलह, पंद्रह, चौदह, तेरह। और आख़िर में सत्रह से बीस।",
            arows=[["seq:1,2,3,4"], ["seq:8,7,6,5"], ["seq:9,10,11,12"], ["seq:16,15,14,13"], ["seq:17,18,19,20"]])
    s += QA("D. Encircle a group of ten and match with the number.", [["🔴*16", "gap", "🍃*20"], ["seq:17,16,20,10"]],
            "पहले दस का घेरा बनाओ, फिर बाक़ी गिनो। बटन कितने हैं और पत्तियाँ कितनी?",
            "बटन — दस और छह, सोलह। पत्तियाँ — दो बार दस, बीस। ऐसे ही दस फूल, और सत्रह मोती।",
            arows=[["🔴*16", "=", "box:16", "gap", "🍃*20", "=", "box:20"]])
    towers = [["tower:5", "tower:6", "tower:3", "tower:4"]]
    s += QA("E. A group of friends built some towers.", towers,
            "सबसे ऊँची मीनार कौन सी है? किसमें सबसे ज़्यादा ब्लॉक हैं, और किसमें सबसे कम?",
            "दूसरी मीनार सबसे ऊँची है — छह ब्लॉक, सबसे ज़्यादा। तीसरी में सबसे कम — तीन ब्लॉक।",
            arows=[["tower:5", "tower:6", "tick", "tower:3", "tower:4"], ["t:most 6 • least 3"]])
    s.append(S("लेट अस डू।", h="Let us Do", rows=[["emoji:✏️"]], theme="leaf"))
    s += QA("A. Circle the smallest number.", [["seq:8,12,6"], ["seq:14,11,19"]], "दोनों पंक्तियों में सबसे छोटी संख्या कौन सी है?",
            "पहली पंक्ति में छह, और दूसरी में ग्यारह।", arows=[["seq:8,12,6", "box:6"], ["seq:14,11,19", "box:11"]])
    s += QA("B. Circle the biggest number.", [["seq:16,19,11"], ["seq:11,17,9"]], "सबसे बड़ी संख्या कौन सी है?",
            "पहली पंक्ति में उन्नीस, और दूसरी में सत्रह।", arows=[["seq:16,19,11", "box:19"], ["seq:11,17,9", "box:17"]])
    s += QA("C. Find the numbers hidden under the paw.", [["seq:_,15,16,_,18"], ["seq:_,12,_,14,15"],
                                                          ["seq:15,_,_,_,19"], ["seq:13,_,15,_,_"]],
            "बिल्ली के पंजों के नीचे कौन सी संख्याएँ छिपी हैं?",
            "पहली — चौदह और सत्रह। दूसरी — ग्यारह और तेरह। तीसरी — सोलह, सत्रह, अठारह। चौथी — चौदह, सोलह, सत्रह।",
            arows=[["seq:14,15,16,17,18"], ["seq:11,12,13,14,15"], ["seq:15,16,17,18,19"], ["seq:13,14,15,16,17"]])
    s += QA("D. Write the numbers from the biggest to the smallest.", [["seq:11,3,16,20,13,9"]],
            "इन्हें सबसे बड़ी से सबसे छोटी के क्रम में लिखो।", "बीस, सोलह, तेरह, ग्यारह, नौ, और तीन।",
            arows=[["seq:20,16,13,11,9,3"]])
    s += QA("E. Let us count and write.", [["🧊*11", "gap", "🪁*1"]], "ब्लॉक कितने हैं? और पतंग पर सफ़ेद बिंदु तेरह हैं — गिनकर देखो।",
            "ब्लॉक ग्यारह हैं — दस और एक। पतंग पर सफ़ेद बिंदु तेरह।", arows=[["🧊*11", "=", "box:11"], ["🪁*1", "t:white dots", "box:13"]])
    s.append(S("एफ़ — एक से बीस तक बिंदु जोड़ो, एक सुंदर चिड़िया बनेगी। यह जानवर नहीं, पक्षी है!",
               h="F. Join the numbers from 1 to 20", rows=[["seq:1,2,3,4,5,6,7,8,9,10"], ["seq:11,12,13,14,15,16,17,18,19,20"],
                                                            ["🐦*1"]], theme="sunny"))
    s.append(S("प्रोजेक्ट — अपने आसपास दस-दस के समूह ढूँढो, जैसे बिंदी के पत्ते पर दस बिंदियाँ। और दस से बीस तक नंबर कार्ड बनाओ।",
               h="Project Work", rows=[["frame:10"]], theme="sunny"))
    return chapter(4, "Making 10", "दस बनाना", s, "How Many?", "शून्य, दस, दस के जोड़े, और बीस तक गिनती")


# ---------------------------------------------------------------- chapter 5
def add_qa(h, a, b, ea, eb=None, think=2.5, theme="leaf", unit=""):
    """A picture addition: a things and b things — how many altogether?"""
    eb = eb or ea
    return QA(h, [[f"{ea}*{a}", "+", f"{eb}*{b}", "=", "T:?"]],
              f"{NUM_HI[a]} {unit} और {NUM_HI[b]} {unit} — मिलकर कितने?",
              f"{NUM_HI[a]} के बाद गिनते जाओ — कुल {NUM_HI[a + b]}। {a} प्लस {b} बराबर {a + b}।",
              arows=[[f"{ea}*{a}", "+", f"{eb}*{b}", "=", f"box:{a + b}"], [f"T:{a} + {b} = {a + b}"]],
              think=think, theme=theme)


def ch5():
    s = []
    s.append(S("दादाजी के साथ पार्क की सैर! पार्क में कुछ बच्चे खेल रहे हैं, और फिर कुछ और बच्चे आ जाते हैं। "
               "जब दो समूह मिलते हैं, तो उन्हें जोड़ते हैं। जोड़ का निशान है — प्लस। और बराबर का निशान — इक्वल्स।",
               h="Going out with Grandfather!", rows=[["🧒*4", "+", "🧒*2"], ["T:+  plus", "T:=  equals"]], theme="sunny"))
    s.append(S("चलो बताओ, कुल कितने? खाली जगह भरो।", h="Tell How many Altogether?", rows=[["emoji:🤔"]], theme="leaf"))
    s += add_qa("4 children and 2 children altogether make ___ children.", 4, 2, "🧒", unit="बच्चे")
    s += add_qa("3 tops and 1 top altogether make ___ tops.", 3, 1, "🪀", unit="लट्टू")
    s += add_qa("3 ants and 2 ants altogether make ___ ants.", 3, 2, "🐜", unit="चींटियाँ")
    s += add_qa("4 pencils and 3 pencils altogether make ___ pencils.", 4, 3, "✏️", unit="पेंसिल")
    s += add_qa("Add and Draw: 6 balls and 2 balls", 6, 2, "🏐", unit="गेंदें")
    s += QA("Add and Draw: 7 + 1", [["tower:7", "+", "tower:1", "=", "T:?"]], "सात पत्थरों की मीनार पर एक और पत्थर रखा — कितने हुए?",
            "सात और एक — आठ।", arows=[["tower:8", "=", "box:8"]])
    s.append(S("लेट अस काउंट — आपके मम्मी-पापा के कुल कितने भाई-बहन हैं? आपके और दोस्त के परिवार में कुल कितने लोग? "
               "दोनों हाथों और पैरों में कुल कितनी उँगलियाँ? — बीस! और उँगलियों पर कितनी संख्याएँ गिन सकते हो? — दस।",
               h="Let us Count", rows=[["hand:5", "hand:5", "+", "🦶*2", "=", "n:20"]], theme="sky"))
    s += QA("Count and write the total number of fingers.", [["hand:4", "+", "hand:3"], ["hand:3", "+", "hand:2"]],
            "उँगलियाँ गिनो — चार और तीन कितने? तीन और दो कितने?", "चार और तीन — सात। तीन और दो — पाँच।",
            arows=[["hand:4", "+", "hand:3", "=", "box:7"], ["hand:3", "+", "hand:2", "=", "box:5"]])
    s += QA("Count and write the total number of fingers.", [["hand:5", "+", "hand:3"], ["hand:4", "+", "hand:0"],
                                                               ["hand:4", "+", "hand:4"]],
            "पाँच और तीन? चार और शून्य? चार और चार?", "पाँच और तीन — आठ। चार और शून्य — चार, क्योंकि शून्य जोड़ने से कुछ नहीं बदलता। चार और चार — आठ।",
            arows=[["T:5 + 3 =", "box:8"], ["T:4 + 0 =", "box:4"], ["T:4 + 4 =", "box:8"]])
    s.append(S("पासों से जोड़ — दो पासे फेंको और दोनों के बिंदु जोड़ो। जिसका जोड़ ज़्यादा, वो जीता।",
               h="Let us Play — Addition with Dice!", rows=[["dice:3", "+", "dice:4", "=", "n:7"]], theme="sunny"))
    rounds = [(5, 1, 4, 1), (2, 2, 2, 5), (1, 4, 4, 4), (3, 1, 2, 3), (4, 2, 4, 3)]
    s += QA("Kishore and Nitya — who won each time?",
            [["t:      Kishore", "t:               Nitya"]] +
            [[f"t:{'ABCDE'[i]}", f"dice:{a}", f"dice:{b}", "gap", f"dice:{c}", f"dice:{d}"] for i, (a, b, c, d) in enumerate(rounds)],
            "किशोर और नित्या ने पासे फेंके। हर बार दोनों का जोड़ निकालो। कौन कितनी बार जीता?",
            "ए — किशोर छह, नित्या पाँच — किशोर जीता। बी — चार और सात — नित्या। सी — पाँच और आठ — नित्या। "
            "डी — चार और पाँच — नित्या। ई — छह और सात — नित्या। किशोर एक बार जीता, नित्या चार बार।",
            arows=[[f"T:{'ABCDE'[i]}   Kishore {a + b} — Nitya {c + d}   → {'Kishore' if a + b > c + d else 'Nitya'}"]
                   for i, (a, b, c, d) in enumerate(rounds)], think=4)
    s += QA("Beads and String", [["T:3 + 4", "beads2:10:3:4"], ["T:4 + 2", "beads2:10:4:2"], ["T:5 + 4", "beads2:10:5:4"]],
            "मोतियों में रंग भरो और कुल गिनो।", "तीन और चार — सात। चार और दो — छह। पाँच और चार — नौ।",
            arows=[["T:3 + 4 =", "box:7"], ["T:4 + 2 =", "box:6"], ["T:5 + 4 =", "box:9"]])
    s += QA("Beads and String", [["T:2 + 7", "beads2:10:2:7"], ["T:7 + 3", "beads2:10:7:3"]],
            "दो और सात? सात और तीन?", "दो और सात — नौ। सात और तीन — दस।", arows=[["T:2 + 7 =", "box:9"], ["T:7 + 3 =", "box:10"]])
    s.append(S("कूदकर जोड़ो! पहली संख्या पर खड़े हो जाओ, और दूसरी संख्या जितनी छलाँगें आगे लगाओ।",
               h="Hop and Find the Sum", rows=[["strip:1-10:4:2"], ["T:4 + 2 = 6"]], theme="sky"))
    for a, b in ((3, 2), (5, 3), (6, 3)):
        s += QA(f"Hop and Find the Sum: {a} + {b}", [[f"strip:1-10:{a}:"]], f"{NUM_HI[a]} से {NUM_HI[b]} छलाँग आगे — कहाँ पहुँचे?",
                f"{NUM_HI[a]} से छलाँग — " + ", ".join(NUM_HI[a + k] for k in range(1, b + 1)) + f"। {a} प्लस {b} बराबर {a + b}।",
                arows=[[f"strip:1-10:{a}:{b}"], [f"T:{a} + {b} = {a + b}"]], think=2.0, theme="sky")
    s += QA("Add in Your Own Way", [["vert:2:+:3:", "vert:5:+:1:", "vert:3:+:3:", "vert:9:+:1:"]],
            "अब्दुल ऊपर-नीचे लिखकर जोड़ता है, और रिहाना एक लाइन में। दोनों तरीक़ों से जवाब एक ही आता है।",
            "दो और तीन — पाँच। पाँच और एक — छह। तीन और तीन — छह। नौ और एक — दस।",
            arows=[["vert:2:+:3:5", "vert:5:+:1:6", "vert:3:+:3:6", "vert:9:+:1:10"]], theme="sky")
    s.append(S("एक ही संख्या कई जोड़ों से बनती है। आठ बनता है — सात और एक, एक और सात, दो और छह, छह और दो, तीन और पाँच, पाँच और तीन, और चार और चार।",
               h="A. Fill up the number pairs — 8", rows=[["T:7+1  1+7  2+6  6+2"], ["T:3+5  5+3  4+4"], ["n:8"]], theme="leaf"))
    s.append(S("पाँच — एक और चार, चार और एक, दो और तीन, तीन और दो। सात — छह और एक, एक और छह, पाँच और दो, दो और पाँच, चार और तीन, तीन और चार।",
               h="Number pairs — 5 and 7", rows=[["n:5", "T:1+4  4+1  2+3  3+2"], ["n:7", "T:6+1  1+6  5+2  2+5  4+3  3+4"]],
               theme="leaf"))
    s.append(S("नौ का पहिया, कोणार्क के सूर्य मंदिर के रथ के पहिये जैसा! एक और आठ, आठ और एक, दो और सात, सात और दो, तीन और छह, छह और तीन, चार और पाँच, पाँच और चार।",
               h="Wheel in Konark Sun Chariot — 9", rows=[["🛞*1", "n:9"], ["T:1+8  8+1  2+7  7+2"], ["T:3+6  6+3  4+5  5+4"]],
               theme="leaf"))
    s += QA("B. Add and match the following.", [["T:1+4     6+3     5+2     0+6"], ["T:4+2     3+4     3+2     5+4"]],
            "पहले जोड़ो, फिर बराबर जोड़ वाले मिलाओ।",
            "एक और चार पाँच — मिलेगा तीन और दो से। छह और तीन नौ — पाँच और चार से। पाँच और दो सात — तीन और चार से। शून्य और छह, छह — चार और दो से।",
            arows=[["T:1+4 = 5 = 3+2"], ["T:6+3 = 9 = 5+4"], ["T:5+2 = 7 = 3+4"], ["T:0+6 = 6 = 4+2"]])
    s.append(S("प्रोजेक्ट — शून्य से नौ तक कार्ड लो, और ऐसे लगाओ कि जोड़ नौ हो। जैसे पाँच और चार, या चार, तीन और दो, या छह और तीन। कितने तरीक़े मिले?",
               h="Project Work — make 9", rows=[["seq:5,4", "T:= 9"], ["seq:4,3,2", "T:= 9"], ["seq:6,3", "T:= 9"]], theme="sunny"))
    s.append(S("जोड़ की कहानियाँ।", h="Addition Story", rows=[["emoji:📖"]], theme="sky"))
    s += QA("A. Raghav has 4 shells and Sarita has 5 shells. How many altogether?", [["🐚*4", "+", "🐚*5"]],
            "राघव के पास चार सीपियाँ, सरिता के पास पाँच। कुल कितनी?", "चार और पाँच — नौ सीपियाँ।",
            arows=[["🐚*4", "+", "🐚*5", "=", "box:9"]], theme="sky")
    s += QA("B. Ranjeet has 3 marbles and Meenakshi has 6. How many in total?", [["🔮*3", "+", "🔮*6"]],
            "रंजीत के पास तीन कंचे, मीनाक्षी के पास छह। कुल कितने?", "तीन और छह — नौ कंचे।",
            arows=[["🔮*3", "+", "🔮*6", "=", "box:9"]], theme="sky")
    s += QA("C. 3 coconuts in one bag and 4 in another. How many in all?", [["🥥*3", "+", "🥥*4"]],
            "एक थैले में तीन नारियल, दूसरे में चार। कुल कितने?", "तीन और चार — सात नारियल।",
            arows=[["🥥*3", "+", "🥥*4", "=", "box:7"]], theme="sky")
    s.append(S("अपने बैग में देखो! मेरे पास तीन किताबें, दोस्त के पास एक — हम दोनों के पास चार। ऐसे ही पेंसिलें और कॉपियाँ गिनकर जोड़ो।",
               h="Let us see what we have in our bags", rows=[["📚*3", "+", "📚*1", "=", "n:4"]], theme="sunny"))
    # subtraction
    s.append(S("कविता — पाँच छोटे बच्चे स्कूल बस में बैठे। हर स्टैंड पर एक बच्चा उतरता है। पाँच से चार, चार से तीन, फिर दो, फिर एक, "
               "और आख़िर में कोई नहीं — शून्य! जब कुछ चीज़ें चली जाती हैं, उसे घटाना कहते हैं। निशान है — माइनस।",
               h="Five Little Children", rows=[["🚌*1", "🧒*5"], ["T:5 → 4 → 3 → 2 → 1 → 0"]], theme="sunny"))
    s += QA("Let us Talk", [["🚌*1", "🧒*5"]], "शुरू में बस में कितने बच्चे? पहले स्टैंड पर कितने उतरे? कितने बचे? आख़िर में कितने?",
            "शुरू में पाँच। पहले स्टैंड पर एक उतरा, चार बचे। दूसरे के बाद तीन, फिर दो, फिर एक, और आख़िर में शून्य।",
            arows=[["T:5 − 1 = 4", "T:4 − 1 = 3"], ["T:3 − 1 = 2", "T:2 − 1 = 1", "T:1 − 1 = 0"]], theme="sunny")
    for h, emo, a, b, say in (("6 frogs, 2 jumped away", "🐸", 6, 2, "छह मेंढक थे, दो कूदकर चले गए"),
                              ("7 balloons, 2 flew away", "🎈", 7, 2, "सात गुब्बारे थे, दो उड़ गए"),
                              ("9 bananas, 6 taken away", "🍌", 9, 6, "नौ केले थे, छह ले गए")):
        s += QA(f"How Many Left? {h}", [[f"{emo}*{a}-{b}"]], f"{say}। कितने बचे?",
                f"जो चले गए उन्हें काटो, बाक़ी गिनो — {NUM_HI[a - b]}। {a} माइनस {b} बराबर {a - b}।",
                arows=[[f"{emo}*{a}-{b}", "=", f"box:{a - b}"], [f"T:{a} − {b} = {a - b}"]], think=2.5)
    for h, emo, a, b, say in (("3 pots, 1 pot broke", "🏺", 3, 1, "तीन मटके थे, एक टूट गया"),
                              ("7 ladoos, 4 eaten", "🍪", 7, 4, "सात लड्डू थे, चार खा लिए"),
                              ("7 balls, 3 taken away", "⚽", 7, 3, "सात गेंदें थीं, बच्चे तीन ले गए")):
        s += QA(f"Draw the objects that are left: {h}", [[f"{emo}*{a}-{b}"]], f"{say}। कितने बचे?",
                f"{a} माइनस {b} — {NUM_HI[a - b]} बचे।", arows=[[f"{emo}*{a - b}", "=", f"box:{a - b}"], [f"T:{a} − {b} = {a - b}"]],
                think=2.0)
    s += QA("C. Manisha has 9 bananas. She ate 3. How many are left?", [["🍌*9-3"]],
            "मनीषा के पास नौ केले थे, उसने तीन खाए। कितने बचे?", "नौ माइनस तीन — छह केले।", arows=[["🍌*9-3", "=", "box:6"]])
    s += QA("There are 8 butterflies. 5 flew away. How many are left?", [["🦋*8-5"]],
            "आठ तितलियाँ थीं, पाँच उड़ गईं। कितनी बचीं?", "आठ माइनस पाँच — तीन तितलियाँ।", arows=[["🦋*8-5", "=", "box:3"]])
    s += QA("How many dots are hidden and how many are visible? (Total 10)",
            [["dots:10"], ["dots:7", "t:+ 3 hidden"], ["dots:5", "t:+ 5 hidden"], ["dots:6", "t:+ ? hidden"]],
            "कार्ड पर कुल दस बिंदु हैं। हाथ से कुछ छिपा दिए। कितने छिपे, कितने दिख रहे?",
            "कोई नहीं छिपा तो दस दिखे। तीन छिपे तो सात दिखे। पाँच छिपे तो पाँच दिखे। छह दिख रहे हैं, तो चार छिपे हैं।",
            arows=[["T:0 + 10", "T:3 + 7", "T:5 + 5", "T:4 + 6"]])
    s.append(S("पीछे की ओर कूदो! घटाने के लिए उतनी छलाँगें पीछे लगाओ। नौ से तीन पीछे — आठ, सात, छह। नौ माइनस तीन बराबर छह।",
               h="Hop backwards on the number strip", rows=[["strip:1-10:9:-3"], ["T:9 − 3 = 6"]], theme="sky"))
    s += QA("B. Jump 4 steps back from 7.", [["strip:1-10:7:"]], "सात से चार छलाँग पीछे — कहाँ पहुँचे?",
            "छह, पाँच, चार, तीन। सात माइनस चार बराबर तीन।", arows=[["strip:1-10:7:-4"], ["T:7 − 4 = 3"]], theme="sky")
    s += QA("Do the subtraction in your own way.", [["T:8 − 2 =", "box:", "T:7 − 3 =", "box:"], ["T:9 − 5 =", "box:", "T:6 − 3 =", "box:"],
                                                     ["T:5 − 1 =", "box:", "T:4 − 2 =", "box:"]],
            "अपने तरीक़े से घटाओ — उँगलियों से, छलाँग से, या चीज़ें काटकर।",
            "आठ माइनस दो छह। सात माइनस तीन चार। नौ माइनस पाँच चार। छह माइनस तीन तीन। पाँच माइनस एक चार। चार माइनस दो दो।",
            arows=[["T:8 − 2 =", "box:6", "T:7 − 3 =", "box:4"], ["T:9 − 5 =", "box:4", "T:6 − 3 =", "box:3"],
                   ["T:5 − 1 =", "box:4", "T:4 − 2 =", "box:2"]], think=4)
    s.append(S("प्रोजेक्ट — घर में कुल कितने लोग हैं? कितने स्कूल जाते हैं, कितने काम पर, और कितने घर पर रहते हैं?",
               h="Project Work", rows=[["🏠*1", "🧑*4"]], theme="sunny"))
    return chapter(5, "How Many?", "कितने हैं?", s, "Vegetable Farm", "जोड़ना और घटाना")


# ---------------------------------------------------------------- chapter 6
def ch6():
    s = []
    s.append(S("रूमी और शमी ने खेत से सब्ज़ियाँ तोड़ीं — टमाटर, गाजर और मूली। देखते हैं दोनों ने मिलकर कितनी तोड़ीं।",
               h="Vegetable Farm", rows=[["🍅*3", "🥕*3", "🫜*2"] if False else ["🍅*3", "🥕*3"]], theme="leaf"))
    for h, emo, a, b, nm in (("A. 7 tomatoes and 5 tomatoes", "🍅", 7, 5, "टमाटर"),
                             ("B. 9 carrots and 4 carrots", "🥕", 9, 4, "गाजर"),
                             ("C. 8 radishes and 8 radishes", "🥬", 8, 8, "मूली")):
        s += QA(h, [[f"{emo}*{a}", "+", f"{emo}*{b}"]], f"{NUM_HI.get(a)} {nm} और {NUM_HI.get(b)} {nm} — कुल कितने?",
                f"बड़ी संख्या {a} से आगे गिनो — {b} बार। {a} प्लस {b} बराबर {a + b}।",
                arows=[[f"{emo}*{a}", "+", f"{emo}*{b}", "=", f"box:{a + b}"]], theme="leaf")
    s.append(S("गिनलड़ी, यानी मोतियों की माला से जोड़। टीचर ने पूछा — बारह और चार कैसे जोड़ें? बच्चे ने कहा — पहले बारह मोती गिने, "
               "फिर चार और — तेरह, चौदह, पंद्रह, सोलह। बारह प्लस चार बराबर सोलह।",
               h="Beads and Mala — 12 + 4 on ginladi", rows=[["beads2:20:12:4"], ["T:12 + 4 = 16"]], theme="sunny"))
    for a, b in ((13, 4), (14, 5)):
        s += QA(f"Show how you can add {a} + {b} on ginladi.", [[f"beads2:20:{a}:0"]], f"{a} मोतियों के बाद {b} और — कितने?",
                f"{a} से आगे {b} — " + ", ".join(str(a + k) for k in range(1, b + 1)) + f"। कुल {a + b}।",
                arows=[[f"beads2:20:{a}:{b}"], [f"T:{a} + {b} = {a + b}"]], think=2.0, theme="sunny")
    s += QA("Show 6 + 8 and 5 + 7 on ginladi.", [["beads2:20:6:8"], ["beads2:20:5:7"]], "छह और आठ? पाँच और सात?",
            "छह और आठ चौदह। पाँच और सात बारह।", arows=[["T:6 + 8 = 14"], ["T:5 + 7 = 12"]], theme="sunny")
    s += QA("Hop and find the sum.", [["strip:1-20:8:5"]], "आठ से पाँच छलाँग आगे?", "नौ, दस, ग्यारह, बारह, तेरह। आठ प्लस पाँच तेरह।",
            arows=[["strip:1-20:8:5"], ["T:8 + 5 = 13"]], theme="sky")
    s += QA("Hop and find the sum.", [["T:13 + 3 =", "box:"], ["T:2 + 16 =", "box:"], ["T:4 + 12 =", "box:"]],
            "तेरह और तीन? दो और सोलह? चार और बारह? याद रखो — बड़ी संख्या से गिनना आसान है।",
            "तेरह और तीन सोलह। दो और सोलह — सोलह से दो आगे, अठारह। चार और बारह — बारह से चार आगे, सोलह।",
            arows=[["T:13 + 3 =", "box:16"], ["T:2 + 16 =", "box:18"], ["T:4 + 12 =", "box:16"]], theme="sky")
    s += QA("Fill the boxes.", [["box:", "T:+", "box:", "T:= 8"], ["box:", "T:+", "box:", "T:= 13"], ["box:", "T:+", "box:", "T:= 10"],
                                ["box:", "T:+", "box:", "T:= 18"]],
            "ख़ाली ख़ानों में ऐसी संख्याएँ भरो कि जोड़ सही आए। कई जवाब हो सकते हैं!",
            "जैसे — पाँच और तीन आठ, दस और तीन तेरह, पाँच और पाँच दस, दस और आठ अठारह।",
            arows=[["box:5", "T:+", "box:3", "T:= 8"], ["box:10", "T:+", "box:3", "T:= 13"], ["box:5", "T:+", "box:5", "T:= 10"],
                   ["box:10", "T:+", "box:8", "T:= 18"]], theme="sky")
    s += QA("A. Sapna has 12 pencils and Gauri has 6. How many in all?", [["✏️*12", "+", "✏️*6"]],
            "सपना के पास बारह रंगीन पेंसिलें, गौरी के पास छह। कुल कितनी?",
            "सपना ने बारह से आगे गिना — तेरह से अठारह। गौरी ने ऐसे किया — बारह यानी दस और दो, दो और छह आठ, दस और आठ अठारह। दोनों का जवाब अठारह।",
            arows=[["T:12 + 6 = 18"], ["T:10 + 2 + 6 = 10 + 8 = 18"]])
    s += QA("B. Aman has 8 laddoos and Charanjeet brought 6.", [["🍪*8", "+", "🍪*6"]], "अमन के आठ लड्डू, चरनजीत लाया छह। कुल?",
            "आठ और छह — चौदह लड्डू।", arows=[["🍪*8", "+", "🍪*6", "=", "box:14"]])
    s += QA("C. Sheena has 12 bangles, she got 6 more.", [["⭕*12", "+", "⭕*6"]], "शीना की बारह चूड़ियाँ, छह और मिलीं। अब कितनी?",
            "बारह और छह — अठारह चूड़ियाँ।", arows=[["⭕*12", "+", "⭕*6", "=", "box:18"]])
    s.append(S("पिकनिक पर क्या ले जाओगे? दोस्त से बात करो, चीज़ें बनाओ, और कुल खाने की चीज़ें गिनकर लिखो।",
               h="Let us Do — Picnic", rows=[["🍎*3", "+", "🥪*2", "+", "🍌*2", "=", "n:7"]], theme="sunny"))
    s.append(S("और बड़ी संख्याओं से घटाना। पंद्रह केले थे, नौ खा लिए — छह बचे। पंद्रह माइनस नौ बराबर छह।",
               h="Subtraction", rows=[["🍌*15-9", "=", "n:6"]], theme="sky"))
    for grp in ((("🟦", 16, 4), ("🟦", 12, 5)), (("🟨", 14, 7), ("🟨", 16, 6)), (("⬛", 15, 5), ("⬛", 15, 0)),
                (("🟫", 17, 9), ("🟫", 13, 3))):
        s += QA("Subtract with some more numbers.", [[f"{e}*{a}-{b}", "gap", f"T:{a} − {b}"] for e, a, b in grp],
                "जितने काटे हैं, उन्हें हटाकर बाक़ी गिनो।",
                " ".join(f"{a} माइनस {b} — {a - b}।" for e, a, b in grp),
                arows=[[f"T:{a} − {b} =", f"box:{a - b}"] for e, a, b in grp], think=3, theme="sky")
    s += QA("Hop and Jump", [["strip:1-20:6:2"], ["strip:1-20:15:-7"]],
            "अंजलि छह से दो छलाँग आगे कूदी। रेणु पंद्रह से सात छलाँग पीछे। दोनों कहाँ पहुँचीं?",
            "छह और दो आठ। पंद्रह माइनस सात भी आठ। दोनों एक ही जगह — आठ पर!",
            arows=[["strip:1-20:6:2"], ["strip:1-20:15:-7"], ["T:6 + 2 = 8 = 15 − 7"]], theme="sunny")
    s += QA("Add, Subtract and Match", [["T:8+7    9+9    10+2    16+1    11+3"],
                                         ["T:15−3    18−1    17−2    18−0    16−2"]],
            "ऊपर के जोड़ और नीचे के घटाव — बराबर जवाब वाले मिलाओ।",
            "आठ और सात पंद्रह — सत्रह माइनस दो। नौ और नौ अठारह — अठारह माइनस शून्य। दस और दो बारह — पंद्रह माइनस तीन। "
            "सोलह और एक सत्रह — अठारह माइनस एक। ग्यारह और तीन चौदह — सोलह माइनस दो।",
            arows=[["T:8+7 = 15 = 17−2", "T:9+9 = 18 = 18−0"], ["T:10+2 = 12 = 15−3", "T:16+1 = 17 = 18−1"],
                   ["T:11+3 = 14 = 16−2"]], think=4)
    s.append(S("कहानी वाले सवाल।", h="Problem Stories", rows=[["emoji:📖"]], theme="leaf"))
    s += QA("A. A potter had 9 diyas. He sold 5. Then he made 7 more.", [["🪔*9-5", "+", "🪔*7"]],
            "कुम्हार के पास नौ दीये थे। पाँच बेचे, फिर सात और बनाए। अब कितने?",
            "पहले नौ माइनस पाँच — चार। फिर चार और सात — ग्यारह दीये।", arows=[["T:9 − 5 = 4"], ["T:4 + 7 = 11"]])
    s += QA("B. 6 children in the bus. 8 more board. 7 get down.", [["🚌*1", "🧒*6"]],
            "बस में छह बच्चे थे। दूसरे स्टॉप पर आठ और चढ़े। तीसरे पर सात उतरे। अब कितने?",
            "छह और आठ — चौदह। चौदह माइनस सात — सात बच्चे।", arows=[["T:6 + 8 = 14"], ["T:14 − 7 = 7"]])
    s += QA("C. 18 seats in a bus, 9 children sitting. How many more can sit?", [["💺*18-9"]],
            "बस में अठारह सीटें, नौ पर बच्चे बैठे हैं। और कितने बैठ सकते हैं?", "अठारह माइनस नौ — नौ और बच्चे बैठ सकते हैं।",
            arows=[["T:18 − 9 = 9"]])
    s += QA("D. Kuljeet had 14 toffees, left with 6. How many did she share?", [["🍬*14"]],
            "कुलजीत के पास चौदह टॉफ़ियाँ थीं। बाँटने के बाद छह बचीं। कितनी बाँटीं?", "चौदह माइनस छह — आठ टॉफ़ियाँ बाँटीं।",
            arows=[["T:14 − 6 = 8"]])
    s += QA("E. Raman got 12 bananas, left with 5. How many did he eat?", [["🍌*12"]],
            "रमन के पास बारह केले थे, पाँच बचे। कितने खाए?", "बारह माइनस पाँच — सात केले खाए।", arows=[["T:12 − 5 = 7"]])
    s.append(S("प्रोजेक्ट — घर पर कोई सब्ज़ी का पौधा लगाओ। उसकी देखभाल करो और बढ़ते हुए पौधे की तस्वीरें बनाओ।",
               h="Project Work", rows=[["🌱*1", "→", "🪴*1", "→", "🍅*3"]], theme="sunny"))
    return chapter(6, "Vegetable Farm", "सब्ज़ियों का खेत", s, "Lina's Family", "बीस तक जोड़ना और घटाना, और कहानी वाले सवाल")


CHAPTERS = {1: ch1, 2: ch2, 3: ch3, 4: ch4, 5: ch5, 6: ch6}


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
