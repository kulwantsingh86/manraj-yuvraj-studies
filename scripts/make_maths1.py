import re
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
    s["narration"] = re.sub(r"_{2,}", "dash", say)  # a blank is read once as "dash"
    s["pause"] = pause
    s.update(kw)
    return s


def QA(h, rows, q, a, opts=None, ans=None, text=None, arows=None, atext=None, think=3.0, theme="leaf"):
    """Question (child thinks), then the solved answer."""
    return [S(q + " सोचो!", h=h, rows=rows, opts=opts, text=text, pause=think, theme=theme),
            S(a, h=h, rows=arows or rows, opts=opts, ans=ans, text=atext or text, pause=1.2, theme=theme)]


def chapter(n, en, hi, slides, nxt, about):
    """Intro/end slides. Everything on screen is English; narration is Hinglish."""
    intro = S(f"Hello kids! आज हम Maths का Chapter {n} पढ़ेंगे — {en}" + ("" if en[-1] in "?!" else ".") + " "
              f"इसमें हम {about} सीखेंगे। तो चलो, शुरू करते हैं!",
              h=f"Chapter {n}", rows=[[f"T:{en}"]], text="Class 1 Maths", text_size=70, theme="sunny", pause=1)
    end = S(f"Well done, kids! आज आपने {about} सीखा। " + (f"Next video में हम पढ़ेंगे — {nxt}. फिर मिलेंगे, bye bye!"
                                                          if nxt else "आपने पूरी book complete कर ली। Bye bye!"),
            h="Well done!", rows=[["emoji:⭐"]], text=(f"Next: {nxt}" if nxt else "Great job!"),
            text_size=66, theme="sunny", pause=2)
    return dict(
        title=f"Class 1 Maths — Chapter {n}",
        theme="sunny",
        narration_language="hi",
        tts_engine="google",
        speed=1.1,
        zoom=False,
        youtube_title=f"Class 1 Maths Chapter {n}: {en} | Explained in Hinglish",
        youtube_description=(
            f"Class 1 Mathematics (Joyful Mathematics) Chapter {n}: {en} — every page and every exercise solved, "
            f"explained in easy Hinglish (Hindi + English).\n"
            f"कक्षा 1 गणित, Chapter {n} — हर page और हर exercise आसान Hinglish में।\n\n"
            f"#Class1Maths #JoyfulMathematics #MathsInHinglish #KidsLearning"),
        slides=[intro] + slides + [end],
    )


# ---------------------------------------------------------------- chapter 1
def ch1():
    s = []
    s.append(S("Book में एक प्यारी सी poem है — Finding the Furry Cat. एक बच्चा अपनी furry cat को ढूँढ रहा है। "
               "Cat कभी किसी चीज़ के on होती है, कभी under, कभी inside. चलो, cat के साथ position words सीखते हैं।",
               h="Let us Sing — Finding the Furry Cat", rows=[["emoji:🐈"]], theme="sky"))
    words = [
        ("on", "🐈", "🚗", "Cat car के ऊपर बैठी है। ऊपर, छूते हुए — इसे कहते हैं on. The cat is on the car."),
        ("under", "🐈", "🛏️", "अब cat bed के नीचे छिपी है। नीचे को कहते हैं under. The cat is under the bed."),
        ("inside", "🐈", "🧺", "Cat basket के अंदर है। अंदर मतलब inside. The cat is inside the basket."),
        ("outside", "🐈", "🏠", "Cat घर के बाहर खड़ी है। बाहर मतलब outside. The cat is outside the house."),
        ("above", "🎩", "🐈", "Hat cat के ऊपर है, पर उसे छू नहीं रही। इसे कहते हैं above. The hat is above the cat."),
        ("below", "🐈", "🧶", "Wool का गोला ऊपर है और cat उसके नीचे। इसे कहते हैं below. The cat is below the ball of wool."),
        ("near", "🐈", "🌳", "Cat tree के पास है। पास मतलब near. The cat is near the tree."),
        ("far", "🐈", "🌳", "अब cat tree से दूर है। दूर मतलब far. The cat is far from the tree."),
    ]
    for i, (en, a, b, say) in enumerate(words):
        rel = {"above": "above", "below": "under"}.get(en, en)
        s.append(S(say, h=en, rows=[[f"pos:{a}:{rel}:{b}"], [f"T:{en}"]], theme=THEMES[i % 3]))
    s.append(S("Poem में cat jar के bottom पर थी, और car के top पर खेल रही थी। "
               "Top मतलब सबसे ऊपर, और bottom मतलब सबसे नीचे।",
               h="top — bottom", rows=[["T:top"], ["emoji:🫙"], ["T:bottom"]], theme="sunny"))
    s.append(S("अब book की पहली exercise. Look at the pictures and encircle the correct word. "
               "Picture देखो और सही word पर circle लगाओ।",
               h="Encircle the correct word", rows=[["emoji:✏️"]], theme="leaf"))
    s += QA("A. The red ball is ___ the bed.", [["pos:🔴:under:🛏️"]],
            "The red ball is ___ the bed. Red ball bed के above है, under है, या on है?",
            "सही answer है — under. Ball bed के नीचे है। The red ball is under the bed.",
            opts=["above", "under", "on"], ans=1)
    s += QA("B. The cat is ___ the car.", [["pos:🐈:on:🚗"]],
            "The cat is ___ the car. Cat car के inside है, outside है, या on है?",
            "सही answer है — on. Cat car के ऊपर बैठी है। The cat is on the car.",
            opts=["inside", "outside", "on"], ans=2)
    s += QA("C. The man is lying ___ the tree.", [["pos:🧑:under:🌳"]],
            "The man is lying ___ the tree. Man tree के under है, inside है, या on है?",
            "सही answer है — under. Man tree के नीचे छाँव में लेटा है। The man is lying under the tree.",
            opts=["under", "inside", "on"], ans=0)
    s += QA("D. The cow is ___ the house.", [["pos:🐄:outside:🏠"]],
            "The cow is ___ the house. Cow घर के inside है, top of है, या outside है?",
            "सही answer है — outside. Cow घर के बाहर खड़ी है। The cow is outside the house.",
            opts=["inside", "top of", "outside"], ans=2)
    s.append(S("Think and answer — सोचो और बताओ।", h="Think and Answer", rows=[["emoji:🤔"]], theme="sky"))
    s += QA("Where do you put your shoes?", [["cap:👟:shoes", "gap", "cap:🚪:room"]],
            "Where do you put your shoes? Shoes कहाँ रखते हो — inside the room या outside the room?",
            "Shoes हम room के बाहर उतारते हैं, ताकि room साफ़ रहे। Outside the room.",
            opts=["Inside", "Outside"], ans=1, theme="sky")
    s += QA("Where do you throw the garbage?", [["cap:🍌:peel", "gap", "cap:🗑️:dustbin"]],
            "Where do you throw the garbage? Garbage यानी कूड़ा — dustbin के inside या outside?",
            "Garbage हमेशा dustbin के inside डालते हैं। Inside the dustbin. सफ़ाई रखना good habit है।",
            opts=["Inside", "Outside"], ans=0, theme="sky")
    s.append(S("Game time! Let us play. दो teams बनाओ। एक team white chalk या red ball छिपाएगी, और position words से hint देगी — "
               "जैसे, the white thing is near the board and under the table. दूसरी team ढूँढेगी।",
               h="Let us Play — Find the Things", rows=[["pos:⚪:under:🪑"]], text="near the board, under the table",
               theme="sunny"))
    s.append(S("एक और game — ball फेंको! Ball basket के inside गई तो सब बोलेंगे — IN! बाहर गिरी तो बोलेंगे — OUT!",
               h="Let us Play — Throw the Ball", rows=[["pos:⚽:inside:🧺", "T:IN"], ["pos:⚽:outside:🧺", "T:OUT"]],
               theme="sunny"))
    s.append(S("अब करके देखो — Let us do.", h="Let us Do", rows=[["emoji:✏️"]], theme="leaf"))
    s += QA("A. Tick the things which are inside.", [["pos:🌼:inside:🧺", "pos:👧:inside:🚗"]],
            "Tick the things which are inside. कौन सी चीज़ें अंदर हैं?",
            "Flowers basket के inside हैं, और girl car के inside बैठी है। दोनों पर tick.",
            arows=[["pos:🌼:inside:🧺", "tick", "pos:👧:inside:🚗", "tick"]])
    s += QA("B. Tick the things which are outside.", [["pos:🐻:outside:⛺", "pos:🦆:outside:📦"]],
            "Tick the things which are outside. कौन सी चीज़ें बाहर हैं?",
            "Bear tent के outside है, और duck box के outside है। दोनों पर tick.",
            arows=[["pos:🐻:outside:⛺", "tick", "pos:🦆:outside:📦", "tick"]])
    s += QA("C. i. A boy is sitting ___ the tree.", [["pos:👦:under:🌳"]],
            "A boy is sitting ___ the tree. On या under?",
            "Boy tree के नीचे बैठकर पढ़ रहा है — a boy is sitting under the tree.", opts=["on", "under"], ans=1)
    s += QA("C. ii. Birds are ___ the tree.", [["pos:🐦:on:🌳"]],
            "Birds are ___ the tree. On या under?",
            "Birds tree की डाल पर बैठी हैं — birds are on the tree.", opts=["on", "under"], ans=0)
    s.append(S("D. Draw a smile below the nose, and eyebrows above the eyes. "
               "मतलब — nose के नीचे smile बनाओ, और eyes के ऊपर eyebrows.",
               h="D. Draw a smile below the nose, eyebrows above the eyes", rows=[["emoji:🙂"]], theme="sunny"))
    s.append(S("E. Our National Flag — तिरंगा। इसमें तीन colours हैं — saffron, white और green. बीच में blue Ashoka Chakra है।",
               h="E. Our National Flag", rows=[["flag"]], theme="sky"))
    flag = [["flag"]]
    s += QA("i. Which colour is at the top of the tiranga?", flag,
            "Which colour is at the top of the tiranga? सबसे ऊपर कौन सा colour है?",
            "सबसे ऊपर saffron colour है।", opts=["white", "saffron", "green"], ans=1, theme="sky")
    s += QA("ii. Which colour is below the white colour?", flag,
            "Which colour is below the white colour? White के नीचे कौन सा colour है?",
            "White के नीचे green colour है।", opts=["pink", "saffron", "green"], ans=2, theme="sky")
    s += QA("iii. Which colour is above the green colour?", flag,
            "Which colour is above the green colour? Green के ऊपर?",
            "Green के ऊपर white colour है।", opts=["white", "saffron", "yellow"], ans=0, theme="sky")
    s += QA("iv. Where is the ashoka chakra?", flag,
            "Where is the Ashoka Chakra? Corner पर, middle में, या side पर?",
            "Ashoka Chakra ठीक बीच में है — in the middle.", opts=["on a corner", "in the middle", "on a side"], ans=1,
            theme="sky")
    tr = "white,blue,red,white,white"
    s.append(S("अब — Chhuk Chhuk goes our Train! इसमें दो नए words हैं — before, यानी पहले; और after, यानी बाद में। "
               "Engine सबसे आगे है, उसके after bogies आती हैं।",
               h="Chhuk Chhuk goes our Train!", rows=[[f"train:{tr}"], ["T:before", "T:after"]], theme="sunny"))
    s += QA("A. How many bogies are there after the engine?", [[f"train:{tr}"]],
            "How many bogies are there after the engine? Engine के बाद कितनी bogies हैं? गिनो।",
            "One, two, three, four, five. Engine के after पाँच bogies हैं — five.", arows=[[f"train:{tr}"], ["box:5"]])
    s += QA("B. How many bogies are there before the red bogie?", [[f"train:{tr}"]],
            "How many bogies are there before the red bogie? Red bogie से पहले कितनी?",
            "Red bogie से पहले — white और blue — दो bogies हैं। Two.", arows=[[f"train:{tr}"], ["box:2"]])
    s.append(S("C. Colour the bogies after the red bogie orange. मतलब red के बाद वाली bogies में orange colour. "
               "D. Colour the bogies before the red bogie blue — red से पहले वाली bogies blue. ऐसी बनेगी हमारी train.",
               h="C, D. Colour the bogies", rows=[["train:blue,blue,red,orange,orange"]],
               text="before red: blue     after red: orange", theme="sunny"))
    s.append(S("Let us play — सब बच्चे एक-दूसरे के कंधे पकड़कर train बनाओ। हर बच्चा बताएगा कि उससे before कौन है और after कौन। "
               "जैसे — No one is before me and Meera is after me.",
               h="Let us Play", rows=[["🧒*5"]], text="No one is before me and Meera is after me.", theme="sky"))
    s.append(S("Suwali और Rohit चीज़ों के groups बना रहे हैं। Suwali ने सारे pebbles एक साथ रखे। "
               "Rohit ने leaves एक group में और chalk pieces दूसरे group में। एक जैसी चीज़ों को साथ रखना — इसे sorting कहते हैं।",
               h="Making groups", rows=[["🪨*5", "gap", "🍃*5", "gap", "⚪*4"]], theme="leaf"))
    s += QA("Why did Suwali make such groups?", [["🔵*5", "gap", "🔴*4", "gap", "🟢*3"]],
            "Suwali ने buttons के तीन groups बनाए। Why did Suwali make such groups?",
            "Suwali ने buttons को colour के हिसाब से sort किया — blue एक साथ, red एक साथ, green एक साथ। By colour.",
            text="by colour")
    s.append(S("Buttons को और तरीक़ों से भी sort कर सकते हैं — by shape, जैसे round और square; by size, बड़े और छोटे; "
               "या by holes — दो holes वाले और चार holes वाले।",
               h="Sort in other ways", rows=[["shape:circle:#3498db", "shape:circle:#e74c3c", "gap",
                                              "shape:square:#2ecc71", "shape:square:#f1c40f"]],
               text="by shape • by size • by holes", theme="leaf"))
    s.append(S("Project work — अपने room या class की shelf सजाओ। दो चीज़ें नीचे वाले खाने में, एक चीज़ ऊपर वाले में। "
               "फिर बताओ कौन सी चीज़ किसके on, under, inside या outside है।",
               h="Project Work", rows=[["emoji:🗄️"]], theme="sky"))
    return chapter(1, "Finding the Furry Cat!", "", s, "What is Long, What is Round?",
                   "position words — on, under, inside, outside, above, below, before और after")


# ---------------------------------------------------------------- chapter 2
def ch2():
    s = []
    s.append(S("विद्या दीदी ने सब बच्चों को गोल घेरे में बिठाया और एक खेल खिलाया — क्या लंबा है? क्या गोल है? चारों ओर देखो! "
               "एक बच्चे ने कहा — मेरा पेंसिल बॉक्स लंबा है और मेरी गेंद गोल है। दूसरे ने कहा — मेरी टाँगें लंबी हैं और मेरा चेहरा गोल है।",
               h="Look Around! — What is long? What is round?", rows=[["cap:✏️:long", "gap", "cap:⚽:round"]], theme="sky"))
    s.append(S("गोल चीज़ें जैसे — गेंद, घड़ी, सिक्का, संतरा। इंग्लिश में गोल को कहते हैं राउंड।",
               h="Round things", rows=[["cap:⚽:ball", "cap:🕐:clock", "cap:🪙:coin", "cap:🍊:orange"]], theme="sunny"))
    s.append(S("लंबी चीज़ें जैसे — पेंसिल, छाता, स्केल, झाड़ू। इंग्लिश में लंबे को कहते हैं लॉन्ग।",
               h="Long things", rows=[["cap:✏️:pencil", "cap:☂️:umbrella", "cap:📏:scale", "cap:🧹:broom"]],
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

_HI100 = """शून्य एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस छत्तीस सैंतीस अड़तीस उनतालीस चालीस इकतालीस बयालीस तैंतालीस चवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस उनचास पचास इक्यावन बावन तिरपन चौवन पचपन छप्पन सत्तावन अट्ठावन उनसठ साठ इकसठ बासठ तिरसठ चौंसठ पैंसठ छियासठ सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर चौहत्तर पचहत्तर छिहत्तर सतहत्तर अठहत्तर उन्यासी अस्सी इक्यासी बयासी तिरासी चौरासी पचासी छियासी सत्तासी अट्ठासी नवासी नब्बे इक्यानवे बानवे तिरानवे चौरानवे पचानवे छियानवे सत्तानवे अट्ठानवे निन्यानवे सौ""".split()
NUM_HI.update({i: w for i, w in enumerate(_HI100)})
_ONES = "Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen Nineteen".split()
_TENS = "_ _ Twenty Thirty Forty Fifty Sixty Seventy Eighty Ninety".split()
for _i in range(100):
    NUM_EN.setdefault(_i, _ONES[_i] if _i < 20 else _TENS[_i // 10] + ("" if _i % 10 == 0 else " " + _ONES[_i % 10]))
NUM_EN[100] = "Hundred"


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

# ---------------------------------------------------------------- chapter 7
def ch7():
    s = []
    fam = ["sz:👴:200", "sz:👵:185", "sz:👨:215", "sz:👩:195", "sz:🧔:260", "sz:👱:205", "sz:👦:150", "sz:👧:130",
           "sz:🧒:120", "sz:👶:90"]
    s.append(S("यह लीना है। वह अपने दादा-दादी, मम्मी-पापा और भाई शानबोर के साथ गाँव में रहती है। पास में उसके चाचा, चाची और "
               "भाई-बहन भी रहते हैं। फ़ोटो खिंचवाते समय लीना स्टूल पर खड़ी हो गई — ताकि वह लंबी दिखे!",
               h="Lina's Family", rows=[fam[:5], fam[5:]], theme="sunny"))
    s += QA("How many members are there in Lina's family?", [fam], "लीना के परिवार में कितने लोग हैं? गिनो।",
            "एक, दो, तीन, चार, पाँच, छह, सात, आठ, नौ, दस। लीना के परिवार में दस लोग हैं।",
            arows=[fam, ["T:10"]], theme="sunny")
    s += QA("Who is the tallest?", [fam], "सबसे लंबा कौन है?",
            "दाढ़ी वाले चाचा सबसे लंबे हैं। और सबसे छोटा — गोद वाला बच्चा।",
            arows=[["sz:🧔:300", "tick", "gap", "sz:👶:90"], ["t:tallest", "sp:300", "t:shortest"]], theme="sunny")
    s.append(S("लंबा और छोटा — ऊँचाई की तुलना। पापा, मम्मी से लंबे हैं। मम्मी, पापा से छोटी हैं। "
               "मम्मी लीना से लंबी हैं, पर पापा से छोटी।",
               h="Tall and Short", rows=[["sz:👨:260", "sz:👩:220", "sz:👧:150"], ["t:taller", "sp:60", "t:shorter"]],
               theme="sky"))
    # near / far
    road = [["cap:🏠:house", "sp:40", "cap:🏪:shop", "sp:420", "cap:🏫:school"]]
    s.append(S("पास और दूर। लीना का घर पहाड़ी पर है। देखो — घर के पास दुकान है, और स्कूल दूर है।",
               h="Near and Far", rows=road, theme="leaf"))
    s += QA("Which is nearest to the shop? Which is farthest from the school?", road,
            "दुकान के सबसे पास क्या है? और स्कूल से सबसे दूर क्या है?",
            "घर, दुकान के सबसे पास है। और घर ही स्कूल से सबसे दूर है।",
            arows=[["cap:🏠:house", "tick", "cap:🏪:shop", "sp:300", "cap:🏫:school"], ["t:near", "sp:500", "t:far"]])
    road2 = [["cap:🧒:child", "sp:30", "cap:🚌:bus", "sp:450", "cap:🏫:school"]]
    s += QA("The child is near the ...? far from the ...?", road2, "बच्चा किसके पास है, और किससे दूर?",
            "बच्चा बस के पास है, और स्कूल से दूर।", arows=road2 + [["t:near the bus", "sp:120", "t:far from the school"]])
    s.append(S("क्या आप जानते हो? दुनिया की सबसे ऊँची मूर्ति हमारे देश में है — स्टैच्यू ऑफ़ यूनिटी। यह गुजरात में है, "
               "सरदार वल्लभभाई पटेल की मूर्ति।",
               h="Statue of Unity", rows=[["flag"], ["T:Tallest statue"], ["t:Gujarat, India"]], theme="sunny"))
    # longest / shortest / thickest / thinnest
    s.append(S("अब लंबाई देखेंगे — सबसे लंबा, सबसे छोटा, सबसे मोटा और सबसे पतला।",
               h="Longest, Shortest", rows=[["rod:700:40:#f1c40f"], ["rod:420:40:#3498db"], ["rod:200:40:#e74c3c"]],
               theme="sky"))
    pens = [["rod:520:34:#f1c40f"], ["rod:760:34:#2ecc71"], ["rod:330:34:#e74c3c"]]
    s += QA("Tick the longest pencil.", pens, "कौन-सी पेंसिल सबसे लंबी है?",
            "हरी पेंसिल सबसे लंबी है। लाल सबसे छोटी।",
            arows=[["rod:520:34:#f1c40f"], ["rod:760:34:#2ecc71", "tick"], ["rod:330:34:#e74c3c"]], theme="sky")
    plaits = [["vrod:260:46:#5d4037", "sp:80", "vrod:470:46:#5d4037", "sp:80", "vrod:360:46:#5d4037"]]
    s += QA("Tick the longest plait.", plaits, "किसकी चोटी सबसे लंबी है?", "बीच वाली चोटी सबसे लंबी है।",
            arows=[["vrod:260:46:#5d4037", "sp:80", "vrod:470:46:#5d4037", "tick", "vrod:360:46:#5d4037"]], theme="sky")
    veg = [["cap:🌶️:chilli", "gap", "rod:620:110:#8bc34a"], ["sp:300", "t:bottle gourd"]]
    s += QA("Tick the shortest.", veg, "मिर्ची और लौकी — कौन छोटी है?", "मिर्ची सबसे छोटी है। लौकी बहुत लंबी होती है।",
            arows=[["cap:🌶️:chilli", "tick", "rod:620:110:#8bc34a"]], theme="sky")
    shirts = [["sz:👕:260", "sz:👕:200", "sz:👕:120"]]
    s += QA("Tick the shortest shirt.", shirts, "कौन-सी कमीज़ सबसे छोटी है?", "सबसे छोटी कमीज़ — आख़िरी वाली।",
            arows=[["sz:👕:260", "sz:👕:200", "sz:👕:120", "tick"]], theme="sky")
    books = [["rod:420:40:#e74c3c"], ["rod:420:120:#3498db"], ["rod:420:70:#2ecc71"]]
    s += QA("Tick the thickest book.", books, "कौन-सी किताब सबसे मोटी है?", "नीली किताब सबसे मोटी है।",
            arows=[["rod:420:40:#e74c3c"], ["rod:420:120:#3498db", "tick"], ["rod:420:70:#2ecc71"]], theme="leaf")
    trees = [["vrod:420:110:#795548", "sp:90", "vrod:420:30:#795548", "sp:90", "vrod:420:65:#795548"]]
    s += QA("Tick the thinnest tree.", trees, "कौन-सा पेड़ का तना सबसे पतला है?", "बीच वाला तना सबसे पतला है।",
            arows=[["vrod:420:110:#795548", "sp:90", "vrod:420:30:#795548", "tick", "vrod:420:65:#795548"]], theme="leaf")
    candles = [["vrod:300:80:#f8bbd0", "sp:90", "vrod:300:36:#f8bbd0", "sp:90", "vrod:300:130:#f8bbd0"]]
    s += QA("Tick the thinnest candle.", candles, "कौन-सी मोमबत्ती सबसे पतली है?", "बीच वाली मोमबत्ती सबसे पतली।",
            arows=[["vrod:300:80:#f8bbd0", "sp:90", "vrod:300:36:#f8bbd0", "tick", "vrod:300:130:#f8bbd0"]], theme="leaf")
    s += QA("Draw a stick longer than this. Draw a rope shorter than this.", [["rod:360:30:#795548"], ["rod:500:18:#9e9e9e"]],
            "इस छड़ी से लंबी छड़ी बनाओ। और इस रस्सी से छोटी रस्सी बनाओ।",
            "लंबी छड़ी — दिए गए से आगे तक खींचो। छोटी रस्सी — पहले ही रोक दो।",
            arows=[["rod:360:30:#795548"], ["rod:600:30:#795548", "tick"], ["rod:500:18:#9e9e9e"], ["rod:260:18:#9e9e9e", "tick"]])
    # handspan
    s.append(S("दादी, चित्रा का स्वेटर बुन रही हैं। वह बित्ते से नापती हैं — अँगूठे से छोटी उँगली तक हाथ फैलाकर। "
               "इसे हैंडस्पैन कहते हैं। छोटी चीज़ें हम उँगलियों से नापते हैं।",
               h="Handspan", rows=[["emoji:🖐️", "gap", "emoji:🧶"]], theme="sunny"))
    s.append(S("अपने बित्ते से नापो — मेज़, बस्ता, ब्लैकबोर्ड, गणित की किताब, अपनी बाँह। हर एक कितने बित्ते का है? "
               "पेन और रबर बित्ते से छोटे हैं — इन्हें उँगलियों से नापो।",
               h="Measure with handspans", rows=[["cap:🪑:table", "cap:🎒:bag", "cap:📘:book", "cap:✏️:pen"]], theme="sunny"))
    for nm, e, a, hi in (("bottle", "#cylinder/#4fc3f7", 0, "बोतल"), ("pencil", "✏️", 1, "पेंसिल"), ("friend's nose", "👃", 1, "दोस्त की नाक"),
                         ("leg", "🦵", 0, "टाँग"), ("key", "🔑", 1, "चाबी")):
        s += QA("Handspan or fingers?", [[f"cap:{e}:{nm}"]], f"{hi} — बित्ते से नापोगे या उँगलियों से?",
                f"{hi} — " + ("बड़ी है, तो बित्ते से।" if a == 0 else "छोटी है, तो उँगलियों से।"),
                opts=["Handspan", "Fingers"], ans=a, think=2.0, theme="sunny")
    s.append(S("पैरों से भी नाप सकते हैं — एक पैर के आगे दूसरा पैर रखकर। अपनी सीट से दरवाज़े तक, कितने क़दम?",
               h="Footspan", rows=[["emoji:🦶", "→", "cap:🚪:door"]], theme="sunny"))
    # heavy / light
    s.append(S("भारी और हल्का। जिसे उठाने में ज़्यादा ज़ोर लगे, वह भारी है।", h="Heavier, Lighter",
               rows=[["emoji:🍉", "gap", "emoji:🍓"], ["t:heavier", "sp:120", "t:lighter"]], theme="leaf"))
    for h, a, b, an, q, ex in (
            ("Which is heavier?", "cap:🪣:bucket", "cap:☕:mug", 0, "बाल्टी या मग — कौन भारी?", "पानी से भरी बाल्टी भारी है।"),
            ("Which is heavier?", "cap:🍉:watermelon", "cap:🍊:orange", 0, "तरबूज़ या संतरा — कौन भारी?", "तरबूज़ भारी है।"),
            ("Which is lighter?", "cap:🧂:salt", "cap:🌾:rice bag", 0, "नमक का पैकेट या चावल की बोरी — कौन हल्का?",
             "नमक का पैकेट हल्का है।"),
            ("Which is lighter?", "cap:🎒:school bag", "cap:#cylinder/#4fc3f7:bottle", 1, "स्कूल बैग या पानी की बोतल — कौन हल्की?",
             "बोतल हल्की है।"),
            ("Colour the heavier one.", "cap:🧺:empty basket", "pos:🐈:inside:🧺", 1, "ख़ाली टोकरी या बिल्ली वाली टोकरी?",
             "बिल्ली वाली टोकरी भारी है।"),
            ("Colour the heavier one.", "cap:🥛:glass", "cap:#cylinder/#4fc3f7:big bottle", 1, "गिलास या बड़ी बोतल?", "बड़ी बोतल भारी है।"),
            ("Colour the heavier one.", "cap:🛏️:quilt", "cap:#rect/#fff176:sponge", 0, "रज़ाई या स्पंज?", "रज़ाई भारी है।"),
            ("Colour the lighter one.", "cap:🥥:coconut", "cap:🍋:lemon", 1, "नारियल या नींबू — कौन हल्का?", "नींबू हल्का है।"),
            ("Colour the lighter one.", "cap:⚾:small ball", "cap:🏀:big ball", 0, "छोटी गेंद या बड़ी गेंद?", "छोटी गेंद हल्की है।"),
            ("Colour the lighter one.", "cap:🧺:empty basket", "pos:🥕:inside:🧺", 0,
             "ख़ाली टोकरी या सब्ज़ियों से भरी टोकरी?", "ख़ाली टोकरी हल्की है।")):
        s += QA(h, [[a, "sp:160", b]], q, ex,
                arows=[[a, "tick", "sp:60", b]] if an == 0 else [[a, "sp:160", b, "tick"]], think=2.0, theme="leaf")
    # capacity
    s.append(S("किसमें ज़्यादा पानी आता है? बाल्टी को भरने के लिए कितने जग लगेंगे? कितने गिलास? "
               "जिस बर्तन में ज़्यादा पानी आता है, वह ज़्यादा भरता है।",
               h="Which holds more?", rows=[["cap:🪣:bucket", "=", "T:? ", "cap:🫖:jugs"]], theme="sky"))
    for a, b, an, q, ex in (("cap:🪣:bucket", "cap:☕:mug", 0, "बाल्टी या मग?", "बाल्टी में ज़्यादा पानी आता है।"),
                            ("cap:☕:cup", "cap:🥛:glass", 1, "कप या गिलास?", "गिलास में ज़्यादा।"),
                            ("sz:🍲:260", "sz:🍲:130", 0, "बड़ा पतीला या छोटा पतीला?", "बड़े पतीले में ज़्यादा।"),
                            ("cap:🥣:small bowl", "cap:#cylinder/#4fc3f7:bottle", 1, "छोटी कटोरी या बोतल?", "बोतल में ज़्यादा।"),
                            ("cap:🧴:small bottle", "cap:🫖:kettle", 1, "छोटी बोतल या केतली?", "केतली में ज़्यादा।")):
        s += QA("Which holds more?", [[a, "sp:160", b]], q, ex,
                arows=[[a, "tick", "sp:60", b]] if an == 0 else [[a, "sp:160", b, "tick"]], think=2.0, theme="sky")
    s.append(S("कितना पानी चाहिए? दाँत साफ़ करने के लिए — एक मग। नहाने के लिए — एक बाल्टी, पूरी टंकी नहीं। "
               "दो गिलास नींबू पानी के लिए — एक जग। पौधे को पानी देने के लिए — एक मग। पानी बचाओ!",
               h="How much water do we need?",
               rows=[["cap:🪥:brushing", "→", "cap:☕:mug", "sp:120", "cap:🛁:bathing", "→", "cap:🪣:bucket"],
                     ["cap:🍋:lemon water", "→", "cap:🫖:jug", "sp:120", "cap:🪴:plant", "→", "cap:☕:mug"]], pause=2, theme="sky"))
    s.append(S("प्रोजेक्ट — काग़ज़ की पट्टियाँ काटो, छोटी और लंबी। घर के बर्तनों में पानी भरकर देखो — किसमें ज़्यादा आता है।",
               h="Project Work", rows=[["rod:200:40:#e74c3c", "rod:400:40:#3498db", "rod:600:40:#2ecc71"]], theme="sunny"))
    return chapter(7, "Lina's Family", "लीना का परिवार", s, "Fun with Numbers",
                   "लंबा-छोटा, पास-दूर, मोटा-पतला, भारी-हल्का और ज़्यादा-कम भरना")


# ---------------------------------------------------------------- chapter 8
def tens(n, how="bundle"):
    t, o = divmod(n, 10)
    r = [f"bundle:{t}"] if t else []
    if o:
        r.append(f"stick:{o}")
    return r


def ch8():
    s = []
    s.append(S("सिमरन संतरे डिब्बों में रख रही थी। एक डिब्बे में दस संतरे आते हैं। उसके पास बाईस संतरे थे। "
               "उसने दो डिब्बे भरे — दस और दस, बीस। और दो संतरे बच गए। बीस और दो — बाईस।",
               h="Fun with Numbers", rows=[["🍊*22"], ["frame:22", "=", "T:22"]], theme="sunny"))
    s.append(S("दस-दस के समूह बनाकर गिनना आसान है। दस का एक समूह — एक दहाई। बचे हुए — इकाई।",
               h="Tens and Ones", rows=[["bundle:2", "stick:3"], ["T:2 tens + 3 ones = 23"]], theme="sunny"))
    for n in (21, 23, 25, 26, 29):
        s += QA("Do you know how many oranges are there?", [[f"frame:{n}"]], f"दो भरे डिब्बे और {n - 20} संतरे — कितने?",
                f"बीस और {n - 20} — {NUM_HI.get(n, n)}।", arows=[[f"frame:{n}"], [f"T:{n}", f"t:{NUM_EN[n]}"]],
                think=2.0, theme="sunny")
    s += QA("Write 21 to 30", [["seq:21,_,_,_,25,_,_,_,_,30"]], "इक्कीस से तीस तक ख़ाली जगह भरो।",
            "इक्कीस, बाईस, तेईस, चौबीस, पच्चीस, छब्बीस, सत्ताईस, अट्ठाईस, उनतीस, तीस।",
            arows=[["seq:21,22,23,24,25,26,27,28,29,30"]], theme="sunny")
    s.append(S("एक माली फूलों की मालाएँ बेच रहा है — हर माला में दस फूल। और एक दादी नीम की दातुन बेच रही हैं — हर गट्ठर में दस दातुन। "
               "चलो गिनें — इकतीस से पचास तक।", h="Number 31 to 50", rows=[["emoji:🌼", "T:= 10", "gap", "bundle:1", "T:= 10"]],
               theme="leaf"))
    for n in (31, 33, 34, 37, 38, 40):
        s += QA("Number 31 to 50", [tens(n)], f"{n // 10} गट्ठर और {n % 10} दातुन — कितनी?",
                f"{n // 10} दहाई, {n % 10} इकाई — {NUM_HI.get(n, n)}।", arows=[tens(n), [f"T:{n}", f"t:{NUM_EN[n]}"]],
                think=2.0, theme="leaf")
    for n in (42, 44, 45, 47, 48, 50):
        s += QA("Number 41 to 50", [tens(n)], "गिनो — दस-दस करके, फिर एक-एक।",
                f"चालीस, फिर {n % 10} और — {NUM_HI.get(n, n)}।" if n % 10 else "पाँच गट्ठर — पचास।",
                arows=[tens(n), [f"T:{n}", f"t:{NUM_EN[n]}"]], think=2.0, theme="leaf")
    s += QA("Count and write the numbers.", [["🌼*10", "T:× 4"], ["🌼*5"]],
            "चार मालाएँ — हर एक में दस फूल — और पाँच अलग फूल। कुल कितने?",
            "दस, बीस, तीस, चालीस — और पाँच। पैंतालीस।", arows=[["frame:45"], ["T:4 tens + 5 = 45"]], theme="sky")
    s += QA("Count and write the numbers.", [tens(47)], "चार गट्ठर दातुन और सात दातुन — कितनी?",
            "चालीस और सात — सैंतालीस। ध्यान रखो — पहले दहाई लिखते हैं, फिर इकाई: चार, सात — सैंतालीस।",
            arows=[tens(47), ["T:47"]], theme="sky")
    s += QA("Count and write the numbers.", [["🏺*3", "+", "✏️*2"]], "तीन डिब्बों में दस-दस पेंसिलें, और दो अलग। कुल?",
            "तीस और दो — बत्तीस।", arows=[["frame:32"], ["T:30 + 2 = 32"]], theme="sky")
    s += QA("Fill up the tens frames to show the number.", [["T:29"], ["T:41"], ["T:30"]],
            "उनतीस, इकतालीस और तीस को टेन-फ़्रेम में कैसे दिखाओगे?",
            "उनतीस — दो पूरे फ़्रेम और नौ। इकतालीस — चार पूरे फ़्रेम और एक। तीस — तीन पूरे फ़्रेम।",
            arows=[["T:29", "frame:29"], ["T:41", "frame:41"], ["T:30", "frame:30"]], think=3.5, theme="sky")
    s += QA("Fill up the missing numbers.", [["seq:34,_,_,_,_,39,_"], ["seq:_,42,_,_,_,46"]],
            "सड़क के मील के पत्थरों पर संख्याएँ भरो — चौंतीस से छियालीस तक।",
            "चौंतीस, पैंतीस, छत्तीस, सैंतीस, अड़तीस, उनतालीस, चालीस, इकतालीस, बयालीस, तैंतालीस, चवालीस, पैंतालीस, छियालीस।",
            arows=[["seq:34,35,36,37,38,39,40"], ["seq:41,42,43,44,45,46"]], think=3.5, theme="leaf")
    s.append(S("प्रोजेक्ट — फ़रहा ने कहा, उसकी माचिस की डिब्बी में पचास से ज़्यादा चीज़ें हैं! आप भी छोटी-छोटी चीज़ें — दाने, बीज, "
               "मोती — इकट्ठी करो और देखो, एक माचिस की डिब्बी में कितनी आती हैं। दस-दस के ढेर बनाकर गिनना।",
               h="Project Work", rows=[["cap:#rect/#f9e79f:matchbox", "gap", "🫘*10"]], theme="sunny"))
    s.append(S("अंकिता अपने घर की दीवार पर छोटे-छोटे शीशे लगा रही है। इन्हें गिनना हो तो — दस-दस की कतारें बनाकर गिनो।",
               h="Numbers from 51 – 99", rows=[["frame:50"], ["T:10, 20, 30, 40, 50"]], theme="sunny"))
    for grp in ((53, 54, 56), (57, 58, 55)):
        s += QA("Count and write the numbers from 51 to 60", [tens(n) for n in grp], "हर पंक्ति में कितनी दातुन हैं?",
                " ".join(f"{NUM_HI.get(n, n)}।" for n in grp), arows=[tens(n) + [f"T:= {n}"] for n in grp], think=3, theme="sunny")
    for grp in ((63, 66, 69), (73, 75, 77), (79, 80)):
        s += QA("Count and write the numbers from 61 to 80", [tens(n) for n in grp], "गट्ठर दस-दस, फिर अलग दातुन — गिनो।",
                " ".join(f"{n // 10} गट्ठर, {n % 10} दातुन — {NUM_HI.get(n, n)}।" if n % 10 else f"{n // 10} गट्ठर — {NUM_HI.get(n, n)}।"
                         for n in grp), arows=[tens(n) + [f"T:= {n}"] for n in grp], think=3, theme="leaf")
    for grp in ((82, 85, 88), (92, 94, 98)):
        s += QA("Count and write the numbers from 81 to 100", [tens(n) for n in grp], "अब बड़ी संख्याएँ — गिनो।",
                " ".join(f"{NUM_HI.get(n, n)}।" for n in grp), arows=[tens(n) + [f"T:= {n}"] for n in grp], think=3, theme="sky")
    s.append(S("निन्यानवे के बाद? दस गट्ठर — दस दहाई — यानी सौ! सौ में तीन अंक होते हैं — एक, शून्य, शून्य।",
               h="100 — Hundred", rows=[["bundle:10"], ["T:10 tens = 100"]], theme="sky"))
    s.append(S("गिनलड़ी का खेल — एक तरफ़ से दूसरी तरफ़ मोतियों की माला बाँधो। कोई भी संख्या कार्ड चुनो — एक से निन्यानवे तक — "
               "और उसे माला पर सही जगह क्लिप से लगाओ। दोस्तों के साथ खेलो!",
               h="Let us Do — ginladi", rows=[["beads2:20:10:5"], ["T:15"]], theme="sunny"))
    s += QA("Count and write the numbers.", [tens(47)], "कितनी दातुन?", "चार गट्ठर और सात — सैंतालीस।",
            arows=[tens(47), ["T:47"]], think=2.0)
    s += QA("Count and write the numbers.", [["frame:40"], ["frame:43"]], "आठ पूरी दस की पट्टियाँ और तीन — कितने?",
            "अस्सी और तीन — तिरासी।", arows=[["frame:40"], ["frame:43"], ["T:83"]], think=2.0)
    s += QA("Count and write the numbers.", [["tower:10", "tower:10", "tower:10", "tower:10", "tower:10", "tower:10", "🟪*6"]],
            "छह मीनारें — हर एक में दस ब्लॉक — और छह अलग ब्लॉक। कुल?", "साठ और छह — छियासठ।",
            arows=[["T:6 tens + 6 = 66"]], think=2.0)
    for a, miss, ex in ((1, "4,6,10,14,16,23,29,37,39,44,46,49",
                         "हर खाना, पिछले से एक ज़्यादा। तीन के बाद चार, पाँच के बाद छह, नौ के बाद दस, तेरह के बाद चौदह, अड़तीस के बाद उनतालीस, अड़तालीस के बाद उनचास।"),
                        (51, "55,57,62,67,70,75,78,85,89,93,99",
                         "चौवन के बाद पचपन, छियासठ के बाद सड़सठ, उनहत्तर के बाद सत्तर, अट्ठानवे के बाद निन्यानवे, और फिर सौ।")):
        s += QA("Make a slide and ladder game by filling the missing numbers.", [[f"grid:{a}:{a + 49}::{miss}"]],
                f"सांप-सीढ़ी का बोर्ड — {NUM_HI[a]} से {NUM_HI[a + 49]} तक। ख़ाली खाने भरो।", ex,
                arows=[[f"grid:{a}:{a + 49}:{miss}"]], think=4, theme="sunny")
    s.append(S("यह चित्र देखो — इसे वारली चित्रकला कहते हैं। यह महाराष्ट्र की मशहूर कला है। इसमें एक झोपड़ी है, पेड़ हैं, "
               "और बहुत सारे लोग काम कर रहे हैं। गिनो — कितने लोग हैं? पेड़ की पत्तियाँ कितनी रेखाओं से बनी हैं?",
               h="Look at the Picture — Warli", rows=[["cap:🛖:1 house", "gap", "🧍*8"], ["T:Warli — Maharashtra"]], pause=2,
               theme="leaf"))
    return chapter(8, "Fun with Numbers", "संख्याओं के साथ मज़ा", s, "Utsav", "इक्कीस से सौ तक संख्याएँ, दहाई और इकाई")


# ---------------------------------------------------------------- chapter 9
def ch9():
    s = []
    s.append(S("उत्सव! जनवरी में देश भर में त्योहार मनाए जाते हैं — मकर संक्रांति, पोंगल, बिहू, लोहड़ी। लोग पतंग उड़ाते हैं, "
               "दरवाज़े पर तोरण लगाते हैं, आँगन में रंगोली बनाते हैं। इन सब में एक चीज़ बार-बार दोहराई जाती है — इसे पैटर्न कहते हैं।",
               h="Utsav", rows=[["🪁*3", "🪔*3", "🌼*3"]], theme="sunny"))
    s.append(S("पैटर्न में कुछ चीज़ें एक क्रम में बार-बार आती हैं। जैसे — पत्ता, फूल, पत्ता, फूल। अगला क्या आएगा? पत्ता!",
               h="What is a pattern?", rows=[["🍃*1", "🌼*1", "🍃*1", "🌼*1", "🍃*1", "box:"]], theme="sunny"))
    pats = [("A. stone, stick", ["🪨*1", "stick:1"], "पत्थर, डंडी"),
            ("B. leaf, flower (toran)", ["🍃*1", "🌼*1"], "पत्ता, फूल"),
            ("C. diya, candle", ["🪔*1", "🕯️*1"], "दीया, मोमबत्ती"),
            ("D. star, bead, bead", ["⭐*1", "🔵*1", "🔵*1"], "तारा, मोती, मोती"),
            ("E. flags", ["shape:triangle:#e74c3c", "shape:triangle:#f1c40f", "shape:triangle:#2ecc71"], "लाल, पीला, हरा झंडा")]
    for h, unit, hi in pats:
        seq = (unit * 4)[:7 if len(unit) == 2 else 7]
        nxt = (unit * 4)[len(seq)]
        s += QA("Extend the pattern. " + h, [seq + ["box:"]], f"{hi} — यह दोहराता है। अगला क्या आएगा?",
                f"क्रम है — {hi}। इसलिए अगला यही आएगा।", arows=[seq + [nxt, "tick"]], think=2.5, theme="sunny")
    thumb = ["shape:circle:#f48fb1", "shape:circle:#333333"]
    s += QA("Munna's thumb print pattern", [(thumb * 3)[:5] + ["box:"]],
            "मुन्ना ने अँगूठे की छाप से पैटर्न बनाया — गुलाबी, काला, गुलाबी, काला, गुलाबी। अगला?",
            "गुलाबी के बाद काला। अगला — काला।", arows=[(thumb * 3)[:6] + ["tick"]], theme="leaf")
    colour = [("red, blue", ["shape:circle:#e74c3c", "shape:circle:#3498db"], "लाल, नीला"),
              ("triangle, square", ["shape:triangle:#f1c40f", "shape:square:#2ecc71"], "पीला त्रिभुज, हरा वर्ग"),
              ("arrows", ["arrow:up", "arrow:right", "arrow:down"], "ऊपर, दाएँ, नीचे"),
              ("hexagon, star, star", ["shape:hexagon:#9b59b6", "shape:star:#f39c12", "shape:star:#f39c12"], "षट्भुज, तारा, तारा")]
    for h, unit, hi in colour:
        n = 5 if len(unit) == 2 else 6
        seq = (unit * 4)[:n]
        ans = (unit * 4)[n:n + 3]
        s += QA("Extend the pattern by colouring. " + h, [seq + ["box:", "box:", "box:"]],
                f"{hi} — आगे के तीन ख़ाने भरो।", f"क्रम दोहराओ — {hi}।", arows=[seq + ans], think=3.0, theme="leaf")
    s += QA("Complete the pattern — growing", [["🔺*1", "sp:40", "🔺*2", "sp:40", "🔺*3", "sp:40", "box:", "box:"]],
            "एक त्रिभुज, दो, तीन — हर बार एक बढ़ता है। आगे?", "चार त्रिभुज, फिर पाँच। यह बढ़ता हुआ पैटर्न है।",
            arows=[["🔺*1", "sp:40", "🔺*2", "sp:40", "🔺*3", "sp:40", "🔺*4", "sp:40", "🔺*5"]], theme="sky")
    s += QA("Complete the pattern — getting smaller", [["🌲*4", "sp:50", "🌲*3", "sp:50", "🌲*2", "sp:50", "box:"]],
            "चार पेड़, तीन, दो — हर बार एक कम। आगे?", "एक पेड़! यह घटता हुआ पैटर्न है।",
            arows=[["🌲*4", "sp:50", "🌲*3", "sp:50", "🌲*2", "sp:50", "🌲*1"]], theme="sky")
    s.append(S("अब संख्याओं के पैटर्न। देखो — हर बार कितना बढ़ रहा है या घट रहा है।", h="Number Patterns",
               rows=[["seq:2,4,6,8"], ["T:+2  +2  +2"]], theme="sky"))
    nums = [("1,3,5,7,_,11,_", "1,3,5,7,9,11,13", "एक, तीन, पाँच, सात — हर बार दो बढ़ता है।", "नौ और तेरह।"),
            ("22,21,20,_,_,17,_", "22,21,20,19,18,17,16", "इल्ली पर — बाईस, इक्कीस, बीस — हर बार एक घटता है।",
             "उन्नीस, अठारह, और सोलह।"),
            ("10,20,30,_,50,_", "10,20,30,40,50,60", "रेलगाड़ी के डिब्बे — दस, बीस, तीस — हर बार दस बढ़ता है।", "चालीस और साठ।"),
            ("11,22,33,_,55,66,_", "11,22,33,44,55,66,77", "ग्यारह, बाईस, तैंतीस — हर बार ग्यारह बढ़ता है। दोनों अंक एक जैसे!",
             "चवालीस और सतहत्तर।"),
            ("5,10,_,20,_,_", "5,10,15,20,25,30", "कमल के पत्तों पर — पाँच, दस — हर बार पाँच बढ़ता है।", "पंद्रह, पच्चीस, तीस।"),
            ("2,5,8,_,_,_,_", "2,5,8,11,14,17,20", "फूलों पर — दो, पाँच, आठ — हर बार तीन बढ़ता है।",
             "ग्यारह, चौदह, सत्रह, बीस।")]
    for q, a, say, ans in nums:
        s += QA("Complete the number pattern.", [[f"seq:{q}"]], say + " ख़ाली जगह भरो।", "जवाब — " + ans,
                arows=[[f"seq:{a}"]], think=3.0, theme="sky")
    s.append(S("कोलम — दक्षिण भारत में घर के आगे बिंदुओं के चारों ओर सुंदर डिज़ाइन बनाते हैं। इसका एक हिस्सा, दूसरे हिस्से जैसा होता है। "
               "किताब में आधा कोलम बना है — दूसरा आधा वैसा ही बनाकर पूरा करो।",
               h="Kolam", rows=[["dots:9", "gap", "shape:star:#e91e63", "gap", "dots:9"]], pause=2, theme="sunny"))
    s.append(S("प्रोजेक्ट — अपने आस-पास पैटर्न ढूँढो। सूरजमुखी के बीज, शहद का छत्ता, ज़ेबरा की धारियाँ, सीप — "
               "प्रकृति में बहुत सारे पैटर्न हैं। पत्तों और फूलों से अपना पैटर्न बनाओ।",
               h="Project Work — patterns in nature", rows=[["cap:🌻:sunflower", "cap:🐝:honeycomb", "cap:🦓:zebra", "cap:🐚:shell"]],
               theme="sunny"))
    return chapter(9, "Utsav", "उत्सव", s, "How do I Spend my Day?", "चीज़ों, रंगों, आकारों और संख्याओं के पैटर्न")


# ---------------------------------------------------------------- chapter 10
def ch10():
    s = []
    s.append(S("यह पीहू है, छह साल की। चलो देखें, पीहू अपना दिन कैसे बिताती है।", h="How do I Spend my Day?",
               rows=[["sz:👧:260"]], theme="sunny"))
    s.append(S("सुबह — सूरज उग रहा है। पीहू उठती है, गुनगुना पानी पीती है, योग करती है, ब्रश करती है, नहाती है, नाश्ता करती है "
               "और स्कूल जाती है।", h="Morning", rows=[["emoji:🌅"], ["cap:🧘:yoga", "cap:🪥:brush", "cap:🛁:bath", "cap:🍳:breakfast",
                                                                 "cap:🏫:school"]], theme="sunny"))
    s.append(S("दोपहर — सूरज सिर के ऊपर है। पीहू दोस्तों के साथ खाना खाती है। घर आकर थोड़ा आराम करती है।",
               h="Afternoon", rows=[["emoji:☀️"], ["cap:🍛:lunch", "cap:🛋️:rest"]], theme="sunny"))
    s.append(S("शाम — सूरज डूब रहा है। पीहू खेलती है और फिर पढ़ाई करती है।", h="Evening",
               rows=[["emoji:🌇"], ["cap:⚽:play", "cap:📚:study"]], theme="sky"))
    s.append(S("रात — आसमान में चाँद और तारे। पीहू खाना खाती है, कहानी की किताब पढ़ती है, और सो जाती है।", h="Night",
               rows=[["emoji:🌙"], ["cap:🍽️:dinner", "cap:📖:story", "cap:😴:sleep"]], theme="sky"))
    for h, items, a, q, ex in (
            ("Tick the morning activities.", ["cap:🛁:bath", "cap:🪥:brush", "cap:😴:sleeping", "cap:🧘:yoga"], (0, 1, 3),
             "इनमें से सुबह के काम कौन-से हैं?", "नहाना, ब्रश करना और योग — सुबह के काम। सोना सुबह का काम नहीं।"),
            ("Tick the day-time activities.", ["cap:📚:study", "cap:😴:sleep", "cap:⚽:play", "cap:🌙:moon"], (0, 2),
             "दिन में हम क्या करते हैं?", "पढ़ना और खेलना — दिन के काम।"),
            ("Tick the night activities.", ["cap:😴:sleep", "cap:🏫:school", "cap:🌙:look at the moon", "cap:🧘:yoga"], (0, 2),
             "रात के काम कौन-से हैं?", "सोना और चाँद देखना — रात के काम।")):
        s += QA(h, [items], q, ex, arows=[[x for i, it in enumerate(items) for x in ([it, "tick"] if i in a else [it])]],
                think=3.0, theme="leaf")
    for e, a, hi in (("🌅", 0, "सूरज उग रहा है — सुबह।"), ("☀️", 1, "सूरज सिर के ऊपर — दोपहर।"),
                     ("🌇", 2, "सूरज डूब रहा है — शाम।"), ("🌃", 3, "चाँद और तारे — रात।")):
        s += QA("Guess the time of the day.", [[f"emoji:{e}"]], "चित्र देखकर बताओ — दिन का कौन-सा समय है?", hi,
                opts=["Morning", "Afternoon", "Evening", "Night"], ans=a, think=2.0, theme="sky")
    s += QA("Which takes longer?", [["cap:🍳:cooking", "sp:160", "cap:🍽️:eating"]], "खाना बनाना या खाना खाना — किसमें ज़्यादा समय लगता है?",
            "खाना बनाने में ज़्यादा समय लगता है।", arows=[["cap:🍳:cooking", "tick", "sp:60", "cap:🍽️:eating"]], theme="sunny")
    s += QA("Which takes longer?", [["cap:🧼:washing hands", "sp:160", "cap:🛢️:filling a tank"]],
            "हाथ धोना या टंकी भरना — किसमें ज़्यादा समय?", "टंकी भरने में ज़्यादा समय लगता है।",
            arows=[["cap:🧼:washing hands", "sp:160", "cap:🛢️:filling a tank", "tick"]], theme="sunny")
    s.append(S("अब मौसम। साल में अलग-अलग मौसम आते हैं — गर्मी, बसंत, बरसात और सर्दी।", h="Seasons",
               rows=[["cap:☀️:summer", "cap:🌸:spring", "cap:🌧️:monsoon", "cap:❄️:winter"]], theme="leaf"))
    for h, items, ans, hi in (
            ("Summer", ["🍦*1", "🥤*1", "🏖️*1"], "गर्मी", "आइसक्रीम, ठंडा पेय, समुद्र तट — ये गर्मी की चीज़ें हैं।"),
            ("Winter", ["🧣*1", "🧤*1", "☕*1"], "सर्दी", "मफ़लर, दस्ताने, गरम चाय — ये सर्दी की चीज़ें हैं।"),
            ("Monsoon", ["🐸*1", "☂️*1", "🌧️*1"], "बरसात", "मेंढक, छाता, बादल और बारिश — ये बरसात की चीज़ें हैं।"),
            ("Spring", ["🌼*1", "🦋*1", "🍎*1"], "बसंत", "फूल, तितली, फल — ये बसंत की चीज़ें हैं।")):
        s += QA("Which season?", [items], "ये चीज़ें किस मौसम की हैं?", hi, opts=["Summer", "Spring", "Monsoon", "Winter"],
                ans=["Summer", "Spring", "Monsoon", "Winter"].index(h), think=2.5, theme="leaf")
    s += QA("Match the clothes with the season.", [["🧥*1", "🧤*1", "☂️*1", "🥾*1", "👒*1", "🩳*1"]],
            "कौन-से कपड़े किस मौसम में पहनते हैं?",
            "स्वेटर और दस्ताने — सर्दी में। छाता और गमबूट — बरसात में। टोपी और निक्कर — गर्मी में।",
            arows=[["🧥*1", "🧤*1", "→", "t:winter"], ["☂️*1", "🥾*1", "→", "t:monsoon"], ["👒*1", "🩳*1", "→", "t:summer"]],
            think=3.5, theme="sky")
    s.append(S("आप अपना दिन कैसे बिताते हो? सुबह, दोपहर, शाम और रात में क्या-क्या करते हो — एक चित्र बनाओ।",
               h="Let us Do", rows=[["emoji:🌅", "emoji:☀️", "emoji:🌇", "emoji:🌙"]], theme="sunny"))
    return chapter(10, "How do I Spend my Day?", "मैं अपना दिन कैसे बिताता हूँ?", s, "How Many Times?",
                   "सुबह, दोपहर, शाम, रात, ज़्यादा-कम समय और मौसम")


# ---------------------------------------------------------------- chapter 11
def groups(e, n, k):
    r = []
    for i in range(n):
        if i:
            r.append("+")
        r.append(f"{e}*{k}")
    return r


def ch11():
    s = []
    s.append(S("चलो मेले में चलें! झूले, रेलगाड़ी, बड़ा झूला और जलेबी। यहाँ हम सीखेंगे — एक जैसे समूहों को जल्दी कैसे गिनें।",
               h="How Many Times?", rows=[["🎠*1", "🚂*1", "🎡*1", "🥨*1"]], theme="sunny"))

    def ask(h, rows, n, k, q, theme, unit=""):
        add = " + ".join([str(k)] * n)
        steps = ", ".join(NUM_HI[k * (i + 1)] for i in range(n))
        return QA(h, rows, q, f"{NUM_HI[k]}-{NUM_HI[k]} करके गिनो — {steps}। यानी {NUM_HI[n]} बार {NUM_HI[k]} — {NUM_HI[n * k]}{unit}।",
                  arows=rows + [[f"T:{add} = {n * k}"], [f"T:{n} times {k} = {n * k}"]], think=3.0, theme=theme)

    def rows_of(e, n, k, per=3):
        out = []
        for i in range(0, n, per):
            out.append([f"{e}*{k}" for _ in range(min(per, n - i))])
        return out

    s += ask("Horse swing", rows_of("🧒", 4, 2, 4), 4, 2, "घोड़े वाले झूले पर चार घोड़े हैं। हर घोड़े पर दो बच्चे। कुल कितने बच्चे?",
             "sunny", " बच्चे")
    s += ask("Toy train", rows_of("🧒", 3, 3), 3, 3, "खिलौना रेलगाड़ी में तीन डिब्बे, हर डिब्बे में तीन बच्चे। कुल?", "sunny", " बच्चे")
    s += ask("Giant wheel", rows_of("🧒", 5, 4, 3), 5, 4, "बड़े झूले में पाँच डिब्बे, हर एक में चार बच्चे। कुल?", "sunny", " बच्चे")
    s += ask("Jalebi", rows_of("🥨", 6, 3), 6, 3, "छह प्लेटें, हर प्लेट में तीन जलेबियाँ। कुल कितनी जलेबियाँ?", "sunny", " जलेबियाँ")
    s.append(S("जब एक ही संख्या बार-बार जोड़ते हैं, तो कहते हैं — इतने बार इतना। जैसे — चार बार दो, आठ। "
               "संख्या पट्टी पर दो-दो की छलाँग लगाओ — दो, चार, छह, आठ।",
               h="Times", rows=[["seq:2,4,6,8"], ["T:4 times 2 = 8"]], theme="sky"))
    s.append(S("पाँच-पाँच की छलाँग — पाँच, दस, पंद्रह, बीस। और दस-दस की — दस, बीस, तीस, चालीस, पचास।",
               h="Skip counting", rows=[["seq:5,10,15,20,25,30"], ["seq:10,20,30,40,50"]], theme="sky"))
    s += ask("Bus — 9 rows of 2 seats", rows_of("💺", 9, 2, 5), 9, 2, "बस में नौ पंक्तियाँ हैं, हर पंक्ति में दो सीटें। कुल कितनी सीटें?",
             "sky", " सीटें")
    s += ask("Bottle crates — 4 crates of 5", rows_of("🥛", 4, 5, 2), 4, 5, "चार क्रेट, हर क्रेट में पाँच बोतलें। कुल कितनी?",
             "sky", " बोतलें")
    s.append(S("चीनू स्कूल का सामान ख़रीदने गया।", h="Cheenu goes shopping", rows=[["sz:🧒:200", "🛒*1"]], theme="leaf"))
    er = [["shape:cube:#f48fb1", "shape:cube:#f48fb1", "sp:90", "shape:cube:#f48fb1", "shape:cube:#f48fb1"]] * 2
    s += ask("Erasers — 4 packs of 2", er, 4, 2, "रबर के चार पैकेट, हर पैकेट में दो रबर। कुल?", "leaf", " रबर")
    s += ask("Pencils — 5 boxes of 3", rows_of("✏️", 5, 3, 3), 5, 3, "पेंसिल के पाँच डिब्बे, हर डिब्बे में तीन पेंसिलें। कुल?", "leaf",
             " पेंसिलें")
    s += ask("Apples — 3 baskets of 3", rows_of("🍎", 3, 3), 3, 3, "तीन टोकरियाँ, हर एक में तीन सेब। कुल?", "leaf", " सेब")
    s.append(S("घर पर खेलो — मुट्ठी भर दाने लो, दो-दो के ढेर बनाओ, फिर तीन-तीन के। गिनो — कितने बार?",
               h="Let us Do", rows=[["🫘*2", "🫘*2", "🫘*2", "🫘*2"]], theme="sunny"))
    return chapter(11, "How Many Times?", "कितनी बार?", s, "How Much Can We Spend?", "एक जैसे समूह जोड़ना — बार-बार जोड़ना")


# ---------------------------------------------------------------- chapter 12
def ch12():
    s = []
    s.append(S("रिया और साहिल अपनी गुल्लक के पैसे गिन रहे हैं। रिया सिक्के गिन रही है — एक, दो, पाँच और दस रुपये के। "
               "साहिल नोट गिन रहा है — दस, बीस, पचास और सौ रुपये के।", h="How Much Can We Spend?",
               rows=[["coin:1", "coin:2", "coin:5", "coin:10"], ["note:10", "note:20", "note:50", "note:100"]], theme="sunny"))
    s += QA("Write their denominations.", [["coin:1", "coin:2", "coin:5", "coin:10"]], "हर सिक्के पर कितने रुपये लिखे हैं?",
            "एक रुपया, दो रुपये, पाँच रुपये, दस रुपये।", arows=[["coin:1", "coin:2", "coin:5", "coin:10"], ["T:₹1   ₹2   ₹5   ₹10"]],
            think=2.5, theme="sunny")
    s += QA("Write their denominations.", [["note:10", "note:20"], ["note:50", "note:100"]], "और ये नोट कितने-कितने रुपये के हैं?",
            "दस रुपये, बीस रुपये, पचास रुपये और सौ रुपये।", arows=[["note:10", "note:20", "note:50", "note:100"], ["T:₹10  ₹20  ₹50  ₹100"]],
            think=2.5, theme="sunny")
    toys = [["cap:🪈:₹10", "cap:🚗:₹14", "cap:🐘:₹15", "cap:⚽:₹20"]]
    s.append(S("रहीम काका खिलौने बेचते हैं। बाँसुरी दस रुपये की, कार चौदह की, हाथी पंद्रह का, और गेंद बीस रुपये की।",
               h="Rahim Kaka — The Toy Seller", rows=toys, theme="leaf"))
    s += QA("A. One ball costs ₹20. Riya gives ___ coins of ₹5.", [["cap:⚽:₹20"], ["coin:5", "T:× ?"]],
            "गेंद बीस रुपये की है। रिया पाँच-पाँच के कितने सिक्के देगी?", "पाँच, दस, पंद्रह, बीस — चार सिक्के।",
            arows=[["coin:5", "coin:5", "coin:5", "coin:5", "=", "T:₹20"]], theme="leaf")
    s += QA("Sahil gives ___ notes of ₹10.", [["cap:⚽:₹20"], ["note:10", "T:× ?"]], "साहिल दस-दस के कितने नोट देगा?",
            "दस और दस, बीस — दो नोट।", arows=[["note:10", "note:10", "=", "T:₹20"]], theme="leaf")
    s += QA("B. Name the toys you can buy for ₹10.", toys, "दस रुपये में कौन-सा खिलौना ले सकते हो?", "बाँसुरी — वह दस रुपये की है।",
            arows=[["cap:🪈:₹10", "tick", "cap:🚗:₹14", "cap:🐘:₹15", "cap:⚽:₹20"]], theme="leaf")
    s += QA("C. Name the toys you can buy for ₹20.", toys, "बीस रुपये में?",
            "गेंद — बीस की। या बाँसुरी। कार, चौदह की भी — छह रुपये बचेंगे। हाथी भी — पाँच बचेंगे।",
            arows=[["cap:🪈:₹10", "tick", "cap:🚗:₹14", "tick", "cap:🐘:₹15", "tick", "cap:⚽:₹20", "tick"]], theme="leaf")
    s += QA("D. Car costs ₹14. Riya has ₹10. How much more?", [["cap:🚗:₹14", "gap", "note:10"]],
            "कार चौदह रुपये की है, रिया के पास दस रुपये। उसे और कितने चाहिए?", "दस से चौदह — ग्यारह, बारह, तेरह, चौदह — चार रुपये और।",
            arows=[["T:14 − 10 = 4"], ["T:₹4 more"]], theme="leaf")
    s += QA("E. Riya and Sahil together have ₹30.", toys, "दोनों के पास मिलाकर तीस रुपये हैं। कौन-से खिलौने ले सकते हैं?",
            "जैसे — गेंद और बाँसुरी, बीस और दस, तीस। या हाथी और कार — पंद्रह और चौदह, उनतीस — यह भी ले सकते हैं, एक रुपया बचेगा।",
            arows=[["cap:⚽:₹20", "+", "cap:🪈:₹10", "=", "T:₹30"], ["cap:🐘:₹15", "+", "cap:🚗:₹14", "=", "T:₹29"]], think=3.5,
            theme="leaf")
    for coins, opts, a, say in ((["coin:1", "coin:1", "coin:5"], ["11", "7", "3"], 1, "एक, दो, और पाँच — सात रुपये।"),
                                (["note:10", "coin:2", "coin:2", "coin:2"], ["13", "18", "16"], 2,
                                 "दस, फिर दो-दो — बारह, चौदह, सोलह। सोलह रुपये।"),
                                (["coin:5", "coin:5", "coin:5", "coin:2", "coin:2"], ["9", "19", "17"], 1,
                                 "पाँच, दस, पंद्रह, फिर सत्रह, उन्नीस। उन्नीस रुपये।")):
        s += QA("Find the total amount and tick the correct option.", [coins], "कुल कितने रुपये?", say,
                opts=opts, ans=a, think=3.0, theme="sky")
    for amt, ways, say in ((20, [["note:10", "note:10"], ["coin:5", "coin:5", "coin:5", "coin:5"], ["note:10", "coin:5", "coin:5"]],
                            "बीस रुपये — दस और दस। या चार पाँच के सिक्के। या दस, पाँच और पाँच।"),
                           (10, [["note:10"], ["coin:5", "coin:5"], ["coin:5", "coin:2", "coin:2", "coin:1"]],
                            "दस रुपये — एक नोट। या दो पाँच के सिक्के। या पाँच, दो, दो और एक।"),
                           (13, [["note:10", "coin:2", "coin:1"], ["coin:5", "coin:5", "coin:2", "coin:1"]],
                            "तेरह रुपये — दस, दो और एक। या पाँच, पाँच, दो और एक।"),
                           (8, [["coin:5", "coin:2", "coin:1"], ["coin:2", "coin:2", "coin:2", "coin:2"]],
                            "आठ रुपये — पाँच, दो और एक। या चार दो-दो के सिक्के।")):
        s += QA(f"Make ₹{amt} in different ways.", [[f"T:₹{amt}"]], f"{NUM_HI[amt]} रुपये — अलग-अलग तरह से कैसे बनाओगे?", say,
                arows=ways, think=3.5, theme="sunny")
    s += QA("Match the same amount.", [["coin:5", "note:10"], ["coin:5", "coin:5"], ["coin:5", "coin:5", "coin:2"]],
            "इतने ही रुपये दूसरी तरह से कैसे होंगे? मिलाओ।",
            "पाँच और दस — पंद्रह, यानी दस का नोट और पाँच का सिक्का। पाँच और पाँच — दस, यानी दस का सिक्का। पाँच, पाँच और दो — बारह, यानी दस और दो।",
            arows=[["coin:5", "note:10", "=", "T:₹15"], ["coin:5", "coin:5", "=", "coin:10"], ["coin:5", "coin:5", "coin:2", "=", "note:10", "coin:2"]],
            think=3.5, theme="sky")
    s.append(S("पैसे बचाना अच्छी आदत है। प्रोजेक्ट — एक पुराने डिब्बे से अपनी गुल्लक बनाओ, घर के बड़ों की मदद से। "
               "और कक्षा में काग़ज़ के नोट-सिक्के बनाकर दुकान-दुकान खेलो!",
               h="Saving money — Gullak", rows=[["emoji:🐷", "coin:1", "coin:2", "coin:5"]], theme="sunny"))
    return chapter(12, "How Much Can We Spend?", "हम कितना ख़र्च कर सकते हैं?", s, "So Many Toys", "सिक्के, नोट, जोड़ और ख़रीदारी")


# ---------------------------------------------------------------- chapter 13
def ch13():
    s = []

    def cg(t):  # car emoji overlap when grouped, so lay them out one by one
        e, _, n = t.partition("*")
        return [f"{e}*1"] * int(n) if e == "🚗" else [t]

    shop = [["🐘*4"], ["🧸*3", "gap", "🚗*1", "🚗*1"], ["🪆*5"]]
    s.append(S("खिलौनों की दुकान! अलमारी में हाथी, टेडी बियर, कारें और गुड़ियाँ हैं। चलो गिनें — कौन-सा खिलौना कितना है।",
               h="So Many Toys", rows=shop, theme="sunny"))
    for e, n, nm, hi in (("🐘", 4, "Elephants", "हाथी"), ("🧸", 3, "Teddy Bears", "टेडी बियर"), ("🚗", 2, "Cars", "कारें"),
                         ("🪆", 5, "Dolls", "गुड़ियाँ")):
        s += QA(f"Find the number of {nm}.", [cg(f"{e}*{n}")], f"कितने {hi}?", f"{NUM_HI[n]} {hi}।",
                arows=[cg(f"{e}*{n}") + ["=", f"box:{n}"]], think=2.0, theme="sunny")
    s.append(S("अब तुलना करें — ज़्यादा, कम या बराबर। जिसकी संख्या बड़ी, वह ज़्यादा।", h="More than / Less than / Equal to",
               rows=[["cap:🐘:4", "cap:🧸:3", "cap:🚗:2", "cap:🪆:5"]], theme="leaf"))
    for q, ra, rb, a, say in (("A. The number of dolls is ___ the number of cars.", "🪆*5", "🚗*2", 0,
                               "गुड़ियाँ पाँच, कारें दो। पाँच, दो से ज़्यादा है — गुड़ियाँ कारों से ज़्यादा।"),
                              ("B. The number of elephants is ___ the number of dolls.", "🐘*4", "🪆*5", 1,
                               "हाथी चार, गुड़ियाँ पाँच। चार कम है — हाथी गुड़ियों से कम।"),
                              ("C. The number of teddy bears is ___ the number of elephants.", "🧸*3", "🐘*4", 1,
                               "टेडी तीन, हाथी चार — टेडी कम।"),
                              ("D. The number of cars is ___ the number of teddy bears.", "🚗*2", "🧸*3", 1,
                               "कारें दो, टेडी तीन — कारें कम।")):
        s += QA(q, [cg(ra), cg(rb)], "ज़्यादा, कम या बराबर?", say, opts=["more than", "less than", "equal to"], ans=a, think=2.5, theme="leaf")
    flowers = [("Blue", "shape:flower:#42a5f5", 7, "नीले"), ("Orange", "shape:flower:#ff7043", 6, "नारंगी"),
               ("Red", "shape:flower:#e53935", 9, "लाल"), ("Purple", "shape:flower:#8e24aa", 8, "बैंगनी")]
    s.append(S("रंग-बिरंगे फूल! बगीचे में आप किस रंग के फूल सबसे ज़्यादा देखते हो? अब इन फूलों को गिनो।",
               h="Colourful Flowers", rows=[[f"{e}"] * 4 for _, e, _, _ in flowers], theme="sky"))
    for nm, e, n, hi in flowers:
        s += QA(f"{nm} flowers", [[e] * n], f"{hi} फूल कितने हैं?", f"{NUM_HI[n]} {hi} फूल।",
                arows=[[e] * n + ["=", f"box:{n}"]], think=2.0, theme="sky")
    s += QA("Least and most", [["T:Blue 7   Orange 6"], ["T:Red 9   Purple 8"]],
            "सबसे कम किस रंग के फूल हैं? और सबसे ज़्यादा?", "सबसे कम — नारंगी, छह। सबसे ज़्यादा — लाल, नौ।",
            arows=[["T:Least: Orange (6)"], ["T:Most: Red (9)"]], think=3.0, theme="sky")
    s += QA("True or False: Red flowers are more than blue flowers.", [["T:Red 9", "T:Blue 7"]], "सही या ग़लत?",
            "लाल नौ, नीले सात। नौ ज़्यादा है — सही।", opts=["True", "False"], ans=0, think=2.0, theme="sky")
    s += QA("True or False: Orange flowers are less than purple flowers.", [["T:Orange 6", "T:Purple 8"]], "सही या ग़लत?",
            "नारंगी छह, बैंगनी आठ। छह कम है — सही।", opts=["True", "False"], ans=0, think=2.0, theme="sky")
    s.append(S("प्रोजेक्ट — रंगीन फूलों की किनारी वाला कार्ड बनाओ। और अपनी कक्षा में पता करो — कितने बच्चों के नाम में तीन अक्षर हैं, "
               "कितनों में चार, और कितनों में चार से ज़्यादा।", h="Project Work", rows=[["🌸*3", "📝*1", "🧒*3"]], theme="sunny"))
    return chapter(13, "So Many Toys", "इतने सारे खिलौने", s, "Puzzles", "गिनना, तुलना करना — ज़्यादा, कम और बराबर")


# ---------------------------------------------------------------- puzzles
def ch14():
    s = []
    s.append(S("आज पहेलियों का दिन है! हर पहेली को ध्यान से देखो, सोचो, और फिर जवाब मिलाओ।", h="Puzzles",
               rows=[["emoji:🧩"]], theme="sunny"))
    s += QA("A. Kopal hid number cards with bowls. Recognise the numbers.", [["T:2  3  8  9  0"], ["T:5  4"]],
            "कटोरियों के नीचे से संख्याओं का आधा हिस्सा दिख रहा है। ये कौन-सी संख्याएँ हैं?",
            "ऊपर की पंक्ति में — दो, तीन, आठ, नौ और शून्य। नीचे — पाँच और चार। अपने दोस्तों के साथ हाथ से संख्या छिपाकर यह खेल खेलो।",
            arows=[["seq:2,3,8,9,0"], ["seq:5,4"]], think=3.0, theme="sunny")
    s.append(S("B. लकड़ी के लट्ठे — एक तरफ़ से गिनो तो चार दिखते हैं, दूसरी तरफ़ से तीन! यह आँखों का धोखा है — "
               "ऐसा चित्र जानबूझकर बनाया गया है। दोनों बच्चे अपनी-अपनी तरफ़ से सही हैं।",
               h="B. Is it 3 logs or 4 logs?", rows=[["T:3 ?", "rod:600:40:#a1887f", "T:4 ?"]], pause=2, theme="sunny"))
    s += QA("C. Help Zarina extend the glasses.", [["🥛*1", "sp:60", "🥛*3", "sp:60", "🥛*6"], ["seq:1,3,6,_,_"]],
            "ज़रीना ने गिलास ऐसे रखे — एक, तीन, छह। आगे कितने?",
            "हर बार नीचे एक पंक्ति बढ़ती है — एक, फिर दो और, फिर तीन और। छह और चार — दस। दस और पाँच — पंद्रह।",
            arows=[["seq:1,3,6,10,15"], ["T:+2  +3  +4  +5"]], theme="sunny")
    s.append(S("D. अक्षरों के जाल में एक से दस तक की संख्याओं के अंग्रेज़ी नाम ढूँढो — वन, टू, थ्री, फ़ोर, फ़ाइव, सिक्स, सेवन, एट, नाइन, टेन। "
               "जैसे पहली पंक्ति में — एट।", h="D. Find the numbers from 1 to 10.",
               rows=[["seq:" + ",".join(w)] for w in ("eightts", "fivehte", "otworxv", "unineoe", "rnttenn", "sixowen")],
               pause=3, theme="leaf"))
    s += QA("E. Fill 1 to 5 so that the sum on both sides is equal.", [["box:"], ["box:", "sp:160", "box:"], ["box:", "sp:420", "box:"]],
            "एक से पाँच तक की संख्याएँ गोलों में भरो, ताकि दोनों तरफ़ का जोड़ बराबर हो।",
            "ऊपर पाँच रखो। बाईं तरफ़ एक और चार, दाईं तरफ़ दो और तीन। पाँच, एक, चार — दस। पाँच, दो, तीन — दस। बराबर!",
            arows=[["box:5"], ["box:1", "sp:160", "box:2"], ["box:4", "sp:420", "box:3"], ["T:5+1+4 = 10 = 5+2+3"]], think=4,
            theme="leaf")
    s += QA("F. Gillu's favourite number is 8.", [["emoji:🐿️", "n:8"]], "ऐसे सवाल बनाओ जिनका जवाब आठ हो — गिल्लू ख़ुश हो जाएगी!",
            "चार और चार। पाँच और तीन। दस माइनस दो। नौ माइनस एक। छह और दो।",
            arows=[["T:4 + 4 = 8", "T:5 + 3 = 8"], ["T:10 − 2 = 8", "T:9 − 1 = 8"]], theme="leaf")
    tri, sq, ci = "shape:triangle:#f1c40f", "shape:square:#3498db", "shape:circle:#e74c3c"
    s += QA("G. Each shape only once in every row and column.", [[tri, "box:", "box:"], ["box:", sq, "box:"], ["box:", "box:", ci]],
            "त्रिभुज, वर्ग और गोला — हर पंक्ति और हर खड़ी कतार में हर आकार सिर्फ़ एक बार।",
            "पहली पंक्ति — त्रिभुज, गोला, वर्ग। दूसरी — गोला, वर्ग, त्रिभुज। तीसरी — वर्ग, त्रिभुज, गोला।",
            arows=[[tri, ci, sq], [ci, sq, tri], [sq, tri, ci]], think=4, theme="sky")
    s.append(S("H. यही खेल चार चीज़ों से — चार बटन, चार कंकड़, चार बीज, चार मिट्टी की गोलियाँ। चार-चार के खानों में ऐसे रखो कि "
               "हर पंक्ति और कतार में हर चीज़ एक ही बार आए। और भी तरीक़े ढूँढो!", h="H. Try with 4 objects",
               rows=[["🔘*1", "🪨*1", "🫘*1", "🟤*1"], ["🫘*1", "🟤*1", "🔘*1", "🪨*1"], ["🪨*1", "🔘*1", "🟤*1", "🫘*1"],
                     ["🟤*1", "🫘*1", "🪨*1", "🔘*1"]], pause=2, theme="sky"))
    s += QA("I. Who am I? (A mirror can help you.)", [["mirror:25", "mirror:73"], ["mirror:52", "mirror:39"]],
            "ये संख्याएँ उल्टी लिखी हैं। शीशे में देखो तो कौन-सी हैं?", "पच्चीस, तिहत्तर, बावन और उनतालीस।",
            arows=[["T:25", "T:73"], ["T:52", "T:39"]], theme="sky")
    who = [("i. Between 5 and 10. Three more when upside down.", 6, "पाँच और दस के बीच, उल्टा करने पर तीन ज़्यादा — छह, उल्टा नौ।"),
           ("ii. 3 more than 8 and 3 less than 14.", 11, "आठ से तीन ज़्यादा — ग्यारह। चौदह से तीन कम — ग्यारह।"),
           ("iii. After 50, before 54. Sum of digits is 7.", 52, "इक्यावन, बावन, तिरपन — बावन, क्योंकि पाँच और दो सात।"),
           ("iv. Just before 40.", 39, "चालीस से ठीक पहले — उनतालीस।"),
           ("v. Add 5 to me and you get 24.", 19, "उन्नीस और पाँच — चौबीस।"),
           ("vi. Just after 35.", 36, "पैंतीस के ठीक बाद — छत्तीस।"),
           ("vii. Reduce 8 from me and 14 is left.", 22, "बाईस में से आठ — चौदह।")]
    for i in range(0, 7, 2):
        grp = who[i:i + 2]
        s += QA("J. Who am I?", [[f"t:{q}"] for q, _, _ in grp], "मैं कौन हूँ?", " ".join(e for _, _, e in grp),
                arows=[[f"t:{q}", f"box:{a}"] for q, a, _ in grp], think=4, theme="leaf")
    s.append(S("K. छह तीलियों से शून्य बना है। एक तीली खिसकाकर दूसरी संख्या बनाओ — बीच में एक तीली लगाओ तो छह या नौ बन जाता है!",
               h="K. Matchstick puzzle", rows=[["n:0", "→", "n:6", "n:9"]], theme="leaf"))
    s.append(S("L और O — घड़े का टूटा टुकड़ा उसके आकार से मिलाकर ढूँढो। और बंदर की परछाईं में वह चुनो जो बिल्कुल बंदर जैसी हो — "
               "पूँछ, हाथ, पैर सब एक जैसे।", h="L. Missing piece   O. Identical shadow", rows=[["🏺*1", "gap", "🐒*1"]], theme="leaf"))
    s += QA("M. How many times can you subtract 5 from 25?", [["T:25"]], "पच्चीस में से पाँच कितनी बार घटा सकते हो?",
            "पच्चीस, बीस, पंद्रह, दस, पाँच, शून्य — पाँच बार।", arows=[["seq:25,20,15,10,5,0"], ["T:5 times"]], theme="sky")
    chart = "seq:4,9,6,7", "seq:16,0,8,5", "seq:15,13,1,2", "seq:17,10,3,12"
    s += QA("N. Place 3 seeds so the sum is 17.", [[c] for c in chart], "तीन बीज ऐसे रखो कि संख्याओं का जोड़ सत्रह हो।",
            "कई तरीक़े हैं — चार, छह, सात। नौ, आठ, शून्य। सोलह, एक, शून्य। दस, सात, शून्य। बारह, पाँच, शून्य।",
            arows=[["T:4 + 6 + 7 = 17"], ["T:9 + 8 + 0 = 17"], ["T:10 + 7 + 0 = 17"]], think=4, theme="sky")
    s += QA("With 2 seeds — total 17?", [[c] for c in chart], "और सिर्फ़ दो बीज हों तो?",
            "सत्रह और शून्य, सोलह और एक, पंद्रह और दो, तेरह और चार, बारह और पाँच, दस और सात, नौ और आठ।",
            arows=[["T:17+0  16+1  15+2"], ["T:13+4  12+5  10+7  9+8"]], think=3, theme="sky")
    s += QA("P. Write 5 to 9 so row and column have the same total.", [["sp:150", "box:", "sp:150"], ["box:", "box:", "box:"],
                                                                         ["sp:150", "box:", "sp:150"]],
            "पाँच से नौ तक की संख्याएँ ऐसे भरो कि पंक्ति और कतार का जोड़ बराबर हो।",
            "बीच में सात। पंक्ति में पाँच, सात, नौ — इक्कीस। कतार में छह, सात, आठ — इक्कीस।",
            arows=[["sp:150", "box:6", "sp:150"], ["box:5", "box:7", "box:9"], ["sp:150", "box:8", "sp:150"]], think=4, theme="sunny")
    s += QA("Q. Get the centre number by addition or subtraction.", [["n:6", "gap", "n:11", "gap", "n:15"]],
            "बीच की संख्या जोड़ या घटाव से बनाओ।",
            "छह — सात माइनस एक, तीन और तीन। ग्यारह — दस और एक, बारह माइनस एक। पंद्रह — दस और पाँच, आठ और सात, बीस माइनस पाँच।",
            arows=[["T:6 = 7 − 1 = 3 + 3"], ["T:11 = 10 + 1 = 12 − 1"], ["T:15 = 10 + 5 = 20 − 5"]], think=3.5, theme="sunny")
    s += QA("R. Write the correct numbers — make 15.", [["seq:3,6,10,4,9,7,2,8"]], "हर संख्या के साथ क्या जोड़ें कि पंद्रह बने?",
            "तीन और बारह, छह और नौ, दस और पाँच, चार और ग्यारह, नौ और छह, सात और आठ, दो और तेरह, आठ और सात।",
            arows=[["T:3+12  6+9  10+5  4+11"], ["T:9+6  7+8  2+13  8+7"]], think=4, theme="sunny")
    s += QA("S. Sarita has coins of ₹10, ₹5, ₹2, ₹1. Fewest coins for ₹49?", [["coin:10", "coin:5", "coin:2", "coin:1"]],
            "उनचास रुपये, कम से कम कितने सिक्कों से?",
            "पहले बड़े सिक्के — चार दस के, चालीस। फिर पाँच — पैंतालीस। फिर दो और दो — उनचास। कुल सात सिक्के।",
            arows=[["coin:10", "coin:10", "coin:10", "coin:10"], ["coin:5", "coin:2", "coin:2", "=", "T:₹49"], ["T:7 coins"]], think=4,
            theme="leaf")
    s += QA("T. Find out the value of orange.", [["🍉*1", "+", "🍉*1", "=", "T:8"], ["🍎*1", "+", "🍉*1", "=", "T:10"], ["🍎*1", "=", "box:"]],
            "दो तरबूज़ आठ, तो एक तरबूज़ कितना? और संतरा?",
            "चार और चार — आठ, तो तरबूज़ चार। संतरा और चार — दस, तो संतरा छह।",
            arows=[["🍉*1", "=", "box:4"], ["🍎*1", "=", "box:6"]], theme="leaf")
    s += QA("U. Ball game — balls 2, 4, 6, 8 (turn one!)", [["seq:2,4,6,8"]],
            "तीन गेंदें चुनो — जोड़ पंद्रह हो। फिर सबसे बड़ा जोड़, और सबसे छोटा। संकेत — गेंद घुमाओ, छह उल्टा होकर नौ बनता है!",
            "पंद्रह — दो, चार, नौ। सबसे बड़ा — चार, आठ, नौ — इक्कीस। सबसे छोटा — दो, चार, छह — बारह।",
            arows=[["T:2 + 4 + 9 = 15"], ["T:4 + 8 + 9 = 21"], ["T:2 + 4 + 6 = 12"]], think=4, theme="sky")
    d = chapter(14, "Puzzles", "पहेलियाँ", s, None, "संख्याओं की मज़ेदार पहेलियाँ")
    d["title"] = "Class 1 Maths — Puzzles"
    d["youtube_title"] = "Class 1 Maths Puzzles | Explained in Hinglish"
    d["slides"][0]["heading"] = "Puzzles"
    d["slides"][0]["narration"] = d["slides"][0]["narration"].replace("आज हम Maths का Chapter 14 पढ़ेंगे — Puzzles.", "आज हम book के last part — Puzzles — solve करेंगे।")
    return d


CHAPTERS = {1: ch1, 2: ch2, 3: ch3, 4: ch4, 5: ch5, 6: ch6, 7: ch7, 8: ch8, 9: ch9, 10: ch10, 11: ch11, 12: ch12, 13: ch13, 14: ch14}


def write(n, data):
    folder = f"chapters/maths1-ch{n:02d}"
    os.makedirs(folder, exist_ok=True)
    if n != 1:  # chapter 1 was written by hand in Hinglish
        from hinglish import hinglish_chapter
        data = hinglish_chapter(data)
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
