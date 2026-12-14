#!/usr/bin/env python3
"""Generate the full Class 1 Punjabi alphabet series (4 parts, each under 15 minutes)
from the lesson table below. Writes chapters/painti-part-N/chapter.yaml.

Each letter: the letter + its name, three picture words (emoji pictures, free Noto font),
then practice quizzes after each group, as in the book.

Run:  python scripts/make_book_parts.py
"""
import os
import yaml

# (letter, name, [(word, emoji or None, fact)], note for letters that never start a word)
L = {}


def letter(ch, name, words=(), note=None, example=None):
    L[ch] = dict(ch=ch, name=name, words=list(words), note=note, example=example)


letter("ੳ", "ਊੜਾ", [("ਊਠ", "🐪", "ਊਠ ਰੇਗਿਸਤਾਨ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ।"),
                    ("ਉੱਲੂ", "🦉", "ਉੱਲੂ ਰਾਤ ਨੂੰ ਜਾਗਦਾ ਹੈ।"),
                    ("ਉੱਨ", "🧶", "ਉੱਨ ਨਾਲ ਗਰਮ ਸਵੈਟਰ ਬਣਦਾ ਹੈ।")])
letter("ਅ", "ਐੜਾ", [("ਅਨਾਰ", None, "ਅਨਾਰ ਦੇ ਦਾਣੇ ਲਾਲ ਹੁੰਦੇ ਹਨ।"),
                    ("ਅੰਬ", "🥭", "ਅੰਬ ਫਲਾਂ ਦਾ ਰਾਜਾ ਹੈ।"),
                    ("ਅੱਖ", "👁️", "ਅੱਖਾਂ ਨਾਲ ਅਸੀਂ ਦੇਖਦੇ ਹਾਂ।")])
letter("ੲ", "ਈੜੀ", [("ਇਮਲੀ", None, "ਇਮਲੀ ਖੱਟੀ ਹੁੰਦੀ ਹੈ।"),
                    ("ਇੰਜਣ", "🚂", "ਇੰਜਣ ਰੇਲ ਨੂੰ ਖਿੱਚਦਾ ਹੈ।"),
                    ("ਇੱਟ", "🧱", "ਇੱਟਾਂ ਨਾਲ ਘਰ ਬਣਦਾ ਹੈ।")])
letter("ਸ", "ਸੱਸਾ", [("ਸੇਬ", "🍎", "ਸੇਬ ਲਾਲ ਅਤੇ ਮਿੱਠਾ ਹੁੰਦਾ ਹੈ।"),
                    ("ਸਲੇਟ", None, "ਸਲੇਟ ਉੱਤੇ ਅਸੀਂ ਲਿਖਦੇ ਹਾਂ।"),
                    ("ਸਪੇਰਾ", "🐍", "ਸਪੇਰਾ ਬੀਨ ਵਜਾਉਂਦਾ ਹੈ।")])
letter("ਹ", "ਹਾਹਾ", [("ਹਾਥੀ", "🐘", "ਹਾਥੀ ਦੀ ਸੁੰਡ ਲੰਮੀ ਹੁੰਦੀ ਹੈ।"),
                    ("ਹੱਥ", "✋", "ਹੱਥ ਨਾਲ ਅਸੀਂ ਲਿਖਦੇ ਹਾਂ।"),
                    ("ਹਾਕੀ", "🏑", "ਹਾਕੀ ਇੱਕ ਖੇਡ ਹੈ।")])
letter("ਕ", "ਕੱਕਾ", [("ਕਬੂਤਰ", "🕊️", "ਕਬੂਤਰ ਅਸਮਾਨ ਵਿੱਚ ਉੱਡਦਾ ਹੈ।"),
                    ("ਕਲਮ", "🖋️", "ਕਲਮ ਨਾਲ ਅਸੀਂ ਲਿਖਦੇ ਹਾਂ।"),
                    ("ਕਾਰ", "🚗", "ਕਾਰ ਸੜਕ ਉੱਤੇ ਚੱਲਦੀ ਹੈ।")])
letter("ਖ", "ਖੱਖਾ", [("ਖੰਭ", "🪶", "ਮੋਰ ਦਾ ਖੰਭ ਬਹੁਤ ਸੋਹਣਾ ਹੁੰਦਾ ਹੈ।"),
                    ("ਖਜੂਰ", None, "ਖਜੂਰ ਮਿੱਠੀ ਹੁੰਦੀ ਹੈ।"),
                    ("ਖੋਤਾ", "🫏", "ਖੋਤਾ ਭਾਰ ਚੁੱਕਦਾ ਹੈ।")])
letter("ਗ", "ਗੱਗਾ", [("ਗਾਂ", "🐄", "ਗਾਂ ਸਾਨੂੰ ਦੁੱਧ ਦਿੰਦੀ ਹੈ।"),
                    ("ਗਾਨੀ", "📿", "ਗਾਨੀ ਗਲ਼ੇ ਵਿੱਚ ਪਾਉਂਦੇ ਹਨ।"),
                    ("ਗੇਂਦ", "🎾", "ਗੇਂਦ ਨਾਲ ਅਸੀਂ ਖੇਡਦੇ ਹਾਂ।")])
letter("ਘ", "ਘੱਗਾ", [("ਘਰ", "🏠", "ਘਰ ਵਿੱਚ ਅਸੀਂ ਰਹਿੰਦੇ ਹਾਂ।"),
                    ("ਘੜੀ", "⌚", "ਘੜੀ ਸਮਾਂ ਦੱਸਦੀ ਹੈ।"),
                    ("ਘੋੜਾ", "🐎", "ਘੋੜਾ ਤੇਜ਼ ਦੌੜਦਾ ਹੈ।")])
letter("ਙ", "ਙੰਙਾ", note="ਙੰਙੇ ਨਾਲ ਕੋਈ ਸ਼ਬਦ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ। ਇਹ ਬਹੁਤ ਘੱਟ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।")
letter("ਚ", "ਚੱਚਾ", [("ਚਰਖਾ", None, "ਚਰਖੇ ਨਾਲ ਸੂਤ ਕੱਤਦੇ ਹਨ।"),
                    ("ਚਮਚਾ", "🥄", "ਚਮਚੇ ਨਾਲ ਖਾਣਾ ਖਾਂਦੇ ਹਾਂ।"),
                    ("ਚਾਕੂ", "🔪", "ਚਾਕੂ ਨਾਲ ਫਲ ਕੱਟਦੇ ਹਨ। ਚਾਕੂ ਵੱਡੇ ਹੀ ਵਰਤਦੇ ਹਨ।")])
letter("ਛ", "ਛੱਛਾ", [("ਛਤਰੀ", "☂️", "ਛਤਰੀ ਮੀਂਹ ਤੋਂ ਬਚਾਉਂਦੀ ਹੈ।"),
                    ("ਛੱਲੀ", "🌽", "ਛੱਲੀ ਭੁੰਨ ਕੇ ਖਾਂਦੇ ਹਾਂ।"),
                    ("ਛੈਣੇ", None, "ਛੈਣੇ ਵਜਾ ਕੇ ਗਾਉਂਦੇ ਹਨ।")])
letter("ਜ", "ਜੱਜਾ", [("ਜੁੱਤੀ", "👞", "ਜੁੱਤੀ ਪੈਰਾਂ ਵਿੱਚ ਪਾਉਂਦੇ ਹਾਂ।"),
                    ("ਜੱਗ", None, "ਜੱਗ ਵਿੱਚ ਪਾਣੀ ਪਾਉਂਦੇ ਹਾਂ।"),
                    ("ਜਹਾਜ਼", "✈️", "ਜਹਾਜ਼ ਅਸਮਾਨ ਵਿੱਚ ਉੱਡਦਾ ਹੈ।")])
letter("ਝ", "ਝੱਜਾ", [("ਝੰਡਾ", "🇮🇳", "ਸਾਡੇ ਝੰਡੇ ਦੇ ਤਿੰਨ ਰੰਗ ਹਨ।"),
                    ("ਝੂਲਾ", None, "ਝੂਲਾ ਝੂਟਣਾ ਬਹੁਤ ਮਜ਼ੇਦਾਰ ਹੈ।"),
                    ("ਝਾੜੂ", "🧹", "ਝਾੜੂ ਨਾਲ ਸਫ਼ਾਈ ਕਰਦੇ ਹਾਂ।")])
letter("ਞ", "ਞੰਞਾ", note="ਞੰਞੇ ਨਾਲ ਵੀ ਕੋਈ ਸ਼ਬਦ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ। ਇਹ ਵੀ ਬਹੁਤ ਘੱਟ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।")
letter("ਟ", "ਟੈਂਕਾ", [("ਟਮਾਟਰ", "🍅", "ਟਮਾਟਰ ਲਾਲ ਹੁੰਦਾ ਹੈ।"),
                     ("ਟੱਬ", "🛁", "ਟੱਬ ਵਿੱਚ ਪਾਣੀ ਭਰਦੇ ਹਾਂ।"),
                     ("ਟੱਲੀ", "🔔", "ਟੱਲੀ ਟਨ-ਟਨ ਵੱਜਦੀ ਹੈ।")])
letter("ਠ", "ਠੱਠਾ", [("ਠੋਡੀ", None, "ਠੋਡੀ ਮੂੰਹ ਦੇ ਹੇਠਾਂ ਹੁੰਦੀ ਹੈ।"),
                    ("ਠੇਲ੍ਹਾ", "🛒", "ਠੇਲ੍ਹੇ ਉੱਤੇ ਸਮਾਨ ਲੱਦਦੇ ਹਨ।"),
                    ("ਠਠੇਰਾ", "🔨", "ਠਠੇਰਾ ਭਾਂਡੇ ਬਣਾਉਂਦਾ ਹੈ।")])
letter("ਡ", "ਡੱਡਾ", [("ਡੱਡੂ", "🐸", "ਡੱਡੂ ਟਪੂਸੀਆਂ ਮਾਰਦਾ ਹੈ।"),
                    ("ਡੱਬਾ", "📦", "ਡੱਬੇ ਵਿੱਚ ਚੀਜ਼ਾਂ ਰੱਖਦੇ ਹਾਂ।"),
                    ("ਡਾਕਟਰ", "🧑‍⚕️", "ਡਾਕਟਰ ਸਾਡਾ ਇਲਾਜ ਕਰਦਾ ਹੈ।")])
letter("ਢ", "ਢੱਡਾ", [("ਢੋਲ", "🪘", "ਢੋਲ ਵੱਜਦਾ ਹੈ ਤਾਂ ਭੰਗੜਾ ਪੈਂਦਾ ਹੈ।"),
                    ("ਢੱਕਣ", None, "ਢੱਕਣ ਨਾਲ ਭਾਂਡਾ ਢੱਕਦੇ ਹਾਂ।"),
                    ("ਢਾਲ", "🛡️", "ਢਾਲ ਨਾਲ ਬਚਾਅ ਕਰਦੇ ਹਨ।")])
letter("ਣ", "ਣਾਣਾ", note="ਣਾਣੇ ਨਾਲ ਕੋਈ ਸ਼ਬਦ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ। ਇਹ ਸ਼ਬਦ ਦੇ ਵਿਚਕਾਰ ਜਾਂ ਅਖੀਰ ਵਿੱਚ ਆਉਂਦਾ ਹੈ।",
       example=("ਪਾਣੀ", "💧", "ਣ"))
letter("ਤ", "ਤੱਤਾ", [("ਤੋਤਾ", "🦜", "ਤੋਤਾ ਹਰੇ ਰੰਗ ਦਾ ਹੁੰਦਾ ਹੈ।"),
                    ("ਤਿਤਲੀ", "🦋", "ਤਿਤਲੀ ਰੰਗ-ਬਰੰਗੀ ਹੁੰਦੀ ਹੈ।"),
                    ("ਤਰਬੂਜ਼", "🍉", "ਤਰਬੂਜ਼ ਅੰਦਰੋਂ ਲਾਲ ਹੁੰਦਾ ਹੈ।")])
letter("ਥ", "ਥੱਥਾ", [("ਥਾਲ਼ੀ", "🍽️", "ਥਾਲ਼ੀ ਵਿੱਚ ਖਾਣਾ ਖਾਂਦੇ ਹਾਂ।"),
                    ("ਥੈਲਾ", "👜", "ਥੈਲੇ ਵਿੱਚ ਸਮਾਨ ਲਿਆਉਂਦੇ ਹਾਂ।"),
                    ("ਥਰਮਸ", None, "ਥਰਮਸ ਵਿੱਚ ਚਾਹ ਗਰਮ ਰਹਿੰਦੀ ਹੈ।")])
letter("ਦ", "ਦੱਦਾ", [("ਦਵਾਤ", None, "ਦਵਾਤ ਵਿੱਚ ਸਿਆਹੀ ਹੁੰਦੀ ਹੈ।"),
                    ("ਦਰਖ਼ਤ", "🌳", "ਦਰਖ਼ਤ ਸਾਨੂੰ ਛਾਂ ਦਿੰਦਾ ਹੈ।"),
                    ("ਦਰਜ਼ੀ", "✂️", "ਦਰਜ਼ੀ ਕੱਪੜੇ ਸਿਊਂਦਾ ਹੈ।")])
letter("ਧ", "ਧੱਦਾ", [("ਧੋਬੀ", "👕", "ਧੋਬੀ ਕੱਪੜੇ ਧੋਂਦਾ ਹੈ।"),
                    ("ਧਾਗਾ", "🧵", "ਧਾਗੇ ਨਾਲ ਸਿਲਾਈ ਹੁੰਦੀ ਹੈ।"),
                    ("ਧੂੰਆਂ", "💨", "ਅੱਗ ਤੋਂ ਧੂੰਆਂ ਉੱਠਦਾ ਹੈ।")])
letter("ਨ", "ਨੱਨਾ", [("ਨਲਕਾ", "🚰", "ਨਲਕੇ ਵਿੱਚੋਂ ਪਾਣੀ ਆਉਂਦਾ ਹੈ।"),
                    ("ਨੱਕ", "👃", "ਨੱਕ ਨਾਲ ਅਸੀਂ ਸੁੰਘਦੇ ਹਾਂ।"),
                    ("ਨਰਸ", "💉", "ਨਰਸ ਮਰੀਜ਼ਾਂ ਦੀ ਦੇਖਭਾਲ ਕਰਦੀ ਹੈ।")])
letter("ਪ", "ਪੱਪਾ", [("ਪਤੰਗ", "🪁", "ਪਤੰਗ ਅਸਮਾਨ ਵਿੱਚ ਉੱਡਦੀ ਹੈ।"),
                    ("ਪਰੀ", "🧚", "ਪਰੀ ਕਹਾਣੀਆਂ ਵਿੱਚ ਆਉਂਦੀ ਹੈ।"),
                    ("ਪਹਾੜ", "⛰️", "ਪਹਾੜ ਬਹੁਤ ਉੱਚਾ ਹੁੰਦਾ ਹੈ।")])
letter("ਫ", "ਫੱਫਾ", [("ਫੁੱਲ", "🌷", "ਫੁੱਲ ਬਹੁਤ ਸੋਹਣੇ ਹੁੰਦੇ ਹਨ।"),
                    ("ਫੁਹਾਰਾ", "⛲", "ਫੁਹਾਰੇ ਵਿੱਚੋਂ ਪਾਣੀ ਉੱਛਲਦਾ ਹੈ।"),
                    ("ਫੁਲਝੜੀ", "🎇", "ਦੀਵਾਲੀ ਉੱਤੇ ਫੁਲਝੜੀ ਚਲਾਉਂਦੇ ਹਾਂ, ਪਰ ਵੱਡਿਆਂ ਦੇ ਨਾਲ।")])
letter("ਬ", "ਬੱਬਾ", [("ਬੱਕਰੀ", "🐐", "ਬੱਕਰੀ ਮੈਂ-ਮੈਂ ਕਰਦੀ ਹੈ।"),
                    ("ਬਾਂਦਰ", "🐒", "ਬਾਂਦਰ ਦਰਖ਼ਤਾਂ ਉੱਤੇ ਟਪੂਸੀਆਂ ਮਾਰਦਾ ਹੈ।"),
                    ("ਬਾਲਕ", "👦", "ਬਾਲਕ ਸਕੂਲ ਜਾਂਦਾ ਹੈ।")])
letter("ਭ", "ਭੱਬਾ", [("ਭਾਲੂ", "🐻", "ਭਾਲੂ ਨੂੰ ਸ਼ਹਿਦ ਪਸੰਦ ਹੈ।"),
                    ("ਭੇਡ", "🐑", "ਭੇਡ ਤੋਂ ਉੱਨ ਮਿਲਦੀ ਹੈ।"),
                    ("ਭਾਂਡੇ", "🍳", "ਭਾਂਡਿਆਂ ਵਿੱਚ ਖਾਣਾ ਬਣਦਾ ਹੈ।")])
letter("ਮ", "ਮੱਮਾ", [("ਮੋਰ", "🦚", "ਮੋਰ ਸਾਡਾ ਕੌਮੀ ਪੰਛੀ ਹੈ।"),
                    ("ਮਟਰ", "🫛", "ਮਟਰ ਹਰੇ ਹੁੰਦੇ ਹਨ।"),
                    ("ਮੱਛੀ", "🐟", "ਮੱਛੀ ਪਾਣੀ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ।")])
letter("ਯ", "ਯੱਯਾ", [("ਯੱਕਾ", None, "ਯੱਕੇ ਨੂੰ ਘੋੜਾ ਖਿੱਚਦਾ ਹੈ।"),
                    ("ਯਾਕ", "🐃", "ਯਾਕ ਠੰਢੇ ਪਹਾੜਾਂ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ।"),
                    ("ਯਾਤਰੀ", "🧳", "ਯਾਤਰੀ ਸਫ਼ਰ ਕਰਦਾ ਹੈ।")])
letter("ਰ", "ਰਾਰਾ", [("ਰੇਲ", "🚆", "ਰੇਲ ਛੁਕ-ਛੁਕ ਕਰਦੀ ਚੱਲਦੀ ਹੈ।"),
                    ("ਰੱਖੜੀ", None, "ਰੱਖੜੀ ਭੈਣ ਆਪਣੇ ਭਰਾ ਨੂੰ ਬੰਨ੍ਹਦੀ ਹੈ।"),
                    ("ਰਿਕਸ਼ਾ", "🛺", "ਰਿਕਸ਼ੇ ਉੱਤੇ ਸਵਾਰੀ ਕਰਦੇ ਹਾਂ।")])
letter("ਲ", "ਲੱਲਾ", [("ਲਾਟੂ", None, "ਲਾਟੂ ਗੋਲ-ਗੋਲ ਘੁੰਮਦਾ ਹੈ।"),
                    ("ਲੜਕੀ", "👧", "ਲੜਕੀ ਸਕੂਲ ਵਿੱਚ ਪੜ੍ਹਦੀ ਹੈ।"),
                    ("ਲਾਰੀ", "🚌", "ਲਾਰੀ ਵਿੱਚ ਸਵਾਰੀਆਂ ਬੈਠਦੀਆਂ ਹਨ।")])
letter("ਵ", "ਵਾਵਾ", [("ਵੰਝਲੀ", "🪈", "ਵੰਝਲੀ ਮਿੱਠੀ ਧੁਨ ਵਜਾਉਂਦੀ ਹੈ।"),
                    ("ਵੱਛਾ", "🐮", "ਵੱਛਾ ਗਾਂ ਦਾ ਬੱਚਾ ਹੁੰਦਾ ਹੈ।"),
                    ("ਵਾਜਾ", "🎹", "ਵਾਜਾ ਵਜਾ ਕੇ ਗਾਉਂਦੇ ਹਾਂ।")])
letter("ੜ", "ੜਾੜਾ", note="ੜਾੜੇ ਨਾਲ ਵੀ ਕੋਈ ਸ਼ਬਦ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ। ਇਹ ਸ਼ਬਦ ਦੇ ਵਿਚਕਾਰ ਜਾਂ ਅਖੀਰ ਵਿੱਚ ਆਉਂਦਾ ਹੈ।",
       example=("ਘੋੜਾ", "🐎", "ੜ"))
letter("ਸ਼", "ਸ਼ੱਸ਼ਾ", [("ਸ਼ਲਗਮ", None, "ਸ਼ਲਗਮ ਇੱਕ ਸਬਜ਼ੀ ਹੈ।"),
                     ("ਸ਼ੇਰ", "🦁", "ਸ਼ੇਰ ਜੰਗਲ ਦਾ ਰਾਜਾ ਹੈ।")])
letter("ਖ਼", "ਖ਼ੱਖ਼ਾ", [("ਖ਼ਰਬੂਜ਼ਾ", "🍈", "ਖ਼ਰਬੂਜ਼ਾ ਮਿੱਠਾ ਹੁੰਦਾ ਹੈ।"),
                     ("ਖ਼ਰਗੋਸ਼", "🐇", "ਖ਼ਰਗੋਸ਼ ਬਹੁਤ ਤੇਜ਼ ਭੱਜਦਾ ਹੈ।")])
letter("ਗ਼", "ਗ਼ੱਗ਼ਾ", [("ਗ਼ਮਲਾ", "🪴", "ਗ਼ਮਲੇ ਵਿੱਚ ਬੂਟਾ ਲਗਾਉਂਦੇ ਹਾਂ।"),
                     ("ਗ਼ੁਬਾਰਾ", "🎈", "ਗ਼ੁਬਾਰਾ ਹਵਾ ਵਿੱਚ ਉੱਡਦਾ ਹੈ।")])
letter("ਜ਼", "ਜ਼ੱਜ਼ਾ", [("ਜ਼ੰਜੀਰ", "⛓️", "ਜ਼ੰਜੀਰ ਦੀਆਂ ਕੜੀਆਂ ਹੁੰਦੀਆਂ ਹਨ।"),
                     ("ਜ਼ੈਬਰਾ", "🦓", "ਜ਼ੈਬਰੇ ਉੱਤੇ ਕਾਲੀਆਂ ਧਾਰੀਆਂ ਹੁੰਦੀਆਂ ਹਨ।")])
letter("ਫ਼", "ਫ਼ੱਫ਼ਾ", [("ਫ਼ਕੀਰ", None, "ਫ਼ਕੀਰ ਸਾਦਾ ਜੀਵਨ ਜੀਉਂਦਾ ਹੈ।"),
                     ("ਫ਼ੁਟਬਾਲ", "⚽", "ਫ਼ੁਟਬਾਲ ਪੈਰਾਂ ਨਾਲ ਖੇਡਦੇ ਹਾਂ।")])
letter("ਲ਼", "ਲ਼ੱਲ਼ਾ", note="ਲ਼ੱਲ਼ੇ ਨਾਲ ਵੀ ਕੋਈ ਸ਼ਬਦ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ। ਇਹ ਸ਼ਬਦ ਦੇ ਵਿਚਕਾਰ ਜਾਂ ਅਖੀਰ ਵਿੱਚ ਆਉਂਦਾ ਹੈ।",
       example=("ਥਾਲ਼ੀ", "🍽️", "ਲ਼"))

PAINTI = "ੳ ਅ ੲ ਸ ਹ ਕ ਖ ਗ ਘ ਙ ਚ ਛ ਜ ਝ ਞ ਟ ਠ ਡ ਢ ਣ ਤ ਥ ਦ ਧ ਨ ਪ ਫ ਬ ਭ ਮ ਯ ਰ ਲ ਵ ੜ".split()
NEW = "ਸ਼ ਖ਼ ਗ਼ ਜ਼ ਫ਼ ਲ਼".split()

# Practice quizzes (picture → which letter?) after each group, as in the book's practice pages.
QUIZ = {
    "ੳ-ਹ": [("ਊਠ", "ੳ"), ("ਸੇਬ", "ਸ"), ("ਹਾਥੀ", "ਹ"), ("ਇੱਟ", "ੲ"), ("ਅੰਬ", "ਅ")],
    "ਕ-ਙ": [("ਕਾਰ", "ਕ"), ("ਖੋਤਾ", "ਖ"), ("ਗਾਂ", "ਗ"), ("ਘਰ", "ਘ")],
    "ਚ-ਞ": [("ਚਮਚਾ", "ਚ"), ("ਛੱਲੀ", "ਛ"), ("ਜਹਾਜ਼", "ਜ"), ("ਝਾੜੂ", "ਝ")],
    "ਟ-ਣ": [("ਟਮਾਟਰ", "ਟ"), ("ਡੱਡੂ", "ਡ"), ("ਢੋਲ", "ਢ"), ("ਠੇਲ੍ਹਾ", "ਠ")],
    "ਤ-ਨ": [("ਤੋਤਾ", "ਤ"), ("ਥਾਲ਼ੀ", "ਥ"), ("ਦਰਖ਼ਤ", "ਦ"), ("ਧਾਗਾ", "ਧ"), ("ਨੱਕ", "ਨ")],
    "ਪ-ਮ": [("ਪਤੰਗ", "ਪ"), ("ਫੁਹਾਰਾ", "ਫ"), ("ਬਾਂਦਰ", "ਬ"), ("ਭੇਡ", "ਭ"), ("ਮੱਛੀ", "ਮ")],
    "ਯ-ੜ": [("ਰੇਲ", "ਰ"), ("ਯਾਕ", "ਯ"), ("ਲੜਕੀ", "ਲ"), ("ਵਾਜਾ", "ਵ")],
    "ਪੈਰ ਬਿੰਦੀ": [("ਗ਼ੁਬਾਰਾ", "ਗ਼"), ("ਖ਼ਰਗੋਸ਼", "ਖ਼"), ("ਜ਼ੈਬਰਾ", "ਜ਼"), ("ਸ਼ੇਰ", "ਸ਼"), ("ਫ਼ੁਟਬਾਲ", "ਫ਼")],
}

PARTS = [
    ("ਭਾਗ 1", "ੳ ਤੋਂ ਙ", [("ੳ ਅ ੲ ਸ ਹ", "ੳ-ਹ"), ("ਕ ਖ ਗ ਘ ਙ", "ਕ-ਙ")]),
    ("ਭਾਗ 2", "ਚ ਤੋਂ ਣ", [("ਚ ਛ ਜ ਝ ਞ", "ਚ-ਞ"), ("ਟ ਠ ਡ ਢ ਣ", "ਟ-ਣ")]),
    ("ਭਾਗ 3", "ਤ ਤੋਂ ਮ", [("ਤ ਥ ਦ ਧ ਨ", "ਤ-ਨ"), ("ਪ ਫ ਬ ਭ ਮ", "ਪ-ਮ")]),
    ("ਭਾਗ 4", "ਯ ਤੋਂ ੜ ਅਤੇ ਪੈਰ ਬਿੰਦੀ ਵਾਲੇ ਅੱਖਰ", [("ਯ ਰ ਲ ਵ ੜ", "ਯ-ੜ"), ("ਸ਼ ਖ਼ ਗ਼ ਜ਼ ਫ਼ ਲ਼", "ਪੈਰ ਬਿੰਦੀ")]),
]

# ੳ has hand-traced strokes (same as lesson 01); other letters are traced automatically.
OORHA_STEPS = [
    [[0.0, 0.364], [1.0, 0.364]],
    [[0.821, 0.364], [0.79, 0.444], [0.714, 0.509], [0.587, 0.552], [0.434, 0.58], [0.268, 0.61]],
    [[0.702, 0.563], [0.76, 0.649], [0.77, 0.768], [0.727, 0.877], [0.6, 0.931], [0.459, 0.926],
     [0.344, 0.872], [0.281, 0.79]],
    [[0.184, 0.364], [0.179, 0.498], [0.191, 0.639], [0.23, 0.736], [0.281, 0.801]],
    [[0.184, 0.364], [0.194, 0.227], [0.268, 0.119], [0.395, 0.061], [0.51, 0.052], [0.638, 0.069],
     [0.745, 0.141], [0.811, 0.242], [0.821, 0.364]],
]
OORHA_SAY = ["ਪਹਿਲਾਂ, ਉੱਪਰ ਇੱਕ ਸਿੱਧੀ ਲਕੀਰ।", "ਫਿਰ ਸੱਜੇ ਪਾਸਿਓਂ ਹੇਠਾਂ ਮੋੜ।", "ਹੁਣ ਹੇਠਾਂ ਗੋਲ ਪੇਟ।",
             "ਫਿਰ ਖੱਬਾ ਪਾਸਾ।", "ਅਤੇ ਅਖੀਰ ਵਿੱਚ ਉੱਪਰ ਗੋਲ ਟੋਪੀ। ਸ਼ਾਬਾਸ਼!"]

THEMES = ["sunny", "sky", "leaf"]
WORDS = {w: (e, f) for x in L.values() for (w, e, f) in x["words"]}
WORDS.update({x["example"][0]: (x["example"][1], "") for x in L.values() if x["example"]})


def oblique(name):
    """ਊੜਾ → ਊੜੇ (used in 'ਊੜੇ ਤੋਂ ਊਠ')."""
    return name[:-1] + "ੇ" if name.endswith("ਾ") else name


# stroke order from the book's writing strips (scripts/stroke_order.yaml → stroke_paths.yaml)
STROKES = yaml.safe_load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stroke_paths.yaml"),
                              encoding="utf-8"))
WRITING = False  # set True to add the stroke-by-stroke writing slide after each letter
COUNT = {1: "ਇੱਕ", 2: "ਦੋ", 3: "ਤਿੰਨ", 4: "ਚਾਰ", 5: "ਪੰਜ", 6: "ਛੇ", 7: "ਸੱਤ", 8: "ਅੱਠ"}


def letter_slides(x, theme):
    ch, name, ob = x["ch"], x["name"], oblique(x["name"])
    s = [dict(heading=name, big=ch, big_size=420, theme=theme,
              narration=f"ਇਹ ਹੈ {name}। ਮੇਰੇ ਨਾਲ ਬੋਲੋ, {name}! {name}!", pause=1.2)]
    for i, (w, e, fact) in enumerate(x["words"]):
        sl = dict(word=w, first=ch, text=fact, text_size=64, theme=theme,
                  narration=f"{ob} ਤੋਂ {w}। {fact} ਬੋਲੋ, {w}!", pause=1.2)
        if e:
            sl.update(big=ch, emoji=e) if i == 0 else sl.update(emoji=e)
        else:
            sl.update(word_size=230)
        s.append(sl)
    if x["note"]:
        sl = dict(big=ch, big_size=320, text=x["note"], text_size=60, theme=theme,
                  narration=x["note"], pause=1.2)
        s.append(sl)
        if x["example"]:
            w, e, part = x["example"]
            s.append(dict(word=w, first=ch, emoji=e, theme=theme,
                          text=f"{w} ਵਿੱਚ {name} ਹੈ।", text_size=64,
                          narration=f"ਜਿਵੇਂ {w}। {w} ਵਿੱਚ {name} ਆਉਂਦਾ ਹੈ।", pause=1.2))
    if WRITING:  # writing slides are switched off: the videos teach reading only
        n = len(STROKES[ch])
        dot = " ਅਤੇ ਅਖੀਰ ਵਿੱਚ ਪੈਰ ਵਿੱਚ ਬਿੰਦੀ।" if ch in NEW else "।"
        s.append(dict(heading=f"ਆਓ {name} ਲਿਖੀਏ!", write=ch, theme="sky",
                      write_narration=(f"ਆਓ {name} ਲਿਖੀਏ। ਨੰਬਰਾਂ ਨੂੰ ਧਿਆਨ ਨਾਲ ਦੇਖੋ, ਇੱਕ ਤੋਂ {COUNT[n]} ਤੱਕ{dot} "
                                       f"ਇੰਜ ਬਣਦਾ ਹੈ {name}। ਸ਼ਾਬਾਸ਼!"), pause=1.0))
    return s


def quiz_slides(key):
    s = [dict(heading="ਆਓ ਅਭਿਆਸ ਕਰੀਏ!", big="? ? ?", big_size=260, theme="leaf",
              text="ਤਸਵੀਰ ਦੇਖੋ ਅਤੇ ਦੱਸੋ — ਇਹ ਕਿਸ ਅੱਖਰ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ?", text_size=60,
              narration="ਆਓ ਅਭਿਆਸ ਕਰੀਏ! ਤਸਵੀਰ ਦੇਖੋ, ਅਤੇ ਦੱਸੋ ਇਹ ਕਿਸ ਅੱਖਰ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ।", pause=1)]
    for w, ch in QUIZ[key]:
        e, _ = WORDS[w]
        s.append(dict(heading="ਦੱਸੋ!", emoji=e, text="?", text_size=140, theme="leaf",
                      narration="ਇਹ ਕੀ ਹੈ? ਇਹ ਕਿਸ ਅੱਖਰ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ?", pause=3))
        s.append(dict(big=ch, emoji=e, word=w, first=ch, theme="leaf",
                      narration=f"ਸ਼ਾਬਾਸ਼! ਇਹ ਹੈ {w}। {w} {oblique(L[ch]['name'])} ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ।", pause=1))
    return s


BASE = {"ਸ਼": "ਸ", "ਖ਼": "ਖ", "ਗ਼": "ਗ", "ਜ਼": "ਜ", "ਫ਼": "ਫ", "ਲ਼": "ਲ"}


def pair_bindi_slides(letters, qkey):
    """The six pair-bindi letters as the book teaches them (pages 39-44): each is a known letter
    with a dot under its foot, which changes its sound. Every letter is shown growing out of its
    base letter, then its picture words; then a spot-the-dot game, the picture quiz and a review."""
    base_row, dot_row = " ".join(BASE[c] for c in letters), " ".join(letters)
    s = [dict(heading="ਪੈਰ ਬਿੰਦੀ ਵਾਲੇ ਅੱਖਰ", big=f"{base_row}\n{dot_row}", big_size=200, line_gap=1.25,
              theme="sky",
              narration=("ਹੁਣ ਆਪਾਂ ਪੈਰ ਬਿੰਦੀ ਵਾਲੇ ਛੇ ਅੱਖਰ ਸਿੱਖਾਂਗੇ। ਇਹ ਉਹੀ ਅੱਖਰ ਹਨ ਜੋ ਆਪਾਂ ਸਿੱਖ ਚੁੱਕੇ ਹਾਂ, "
                         "ਪਰ ਇਹਨਾਂ ਦੇ ਪੈਰ ਵਿੱਚ, ਭਾਵ ਹੇਠਾਂ, ਇੱਕ ਬਿੰਦੀ ਲੱਗੀ ਹੁੰਦੀ ਹੈ। "
                         "ਬਿੰਦੀ ਲੱਗਣ ਨਾਲ ਅੱਖਰ ਦੀ ਆਵਾਜ਼ ਬਦਲ ਜਾਂਦੀ ਹੈ।"), pause=1.5)]
    for t, ch in enumerate(letters):
        x, b = L[ch], L[BASE[ch]]
        theme = THEMES[t % 3]
        bob = oblique(b["name"])
        intro = dict(heading=x["name"], big=f"{BASE[ch]} → {ch}", big_size=300, theme=theme,
                     text=f"{bob} ਪੈਰ ਬਿੰਦੀ", text_size=80,
                     narration=(f"ਇਹ ਹੈ {b['name']}। {bob} ਦੇ ਪੈਰ ਵਿੱਚ ਬਿੰਦੀ ਲਗਾਓ, ਤਾਂ ਬਣ ਜਾਂਦਾ ਹੈ {x['name']}। "
                                f"ਇਸ ਨੂੰ {bob} ਪੈਰ ਬਿੰਦੀ ਵੀ ਕਹਿੰਦੇ ਹਨ। ਮੇਰੇ ਨਾਲ ਬੋਲੋ, {x['name']}! {x['name']}!"),
                     pause=1.2)
        s += [intro] + letter_slides(x, theme)[1:]
    # spot the dot — the book's "ਭੁਲਾਵੇਂ ਅੱਖਰ" (letters that look alike)
    s.append(dict(heading="ਬਿੰਦੀ ਲੱਭੋ!", big="ਸ ਸ਼", big_size=300, theme="leaf",
                  text="ਦੋ ਅੱਖਰ ਇੱਕੋ ਜਿਹੇ ਲੱਗਦੇ ਹਨ — ਬਿੰਦੀ ਵਾਲਾ ਲੱਭੋ।", text_size=60,
                  narration=("ਆਓ ਇੱਕ ਖੇਡ ਖੇਡੀਏ! ਦੋ ਅੱਖਰ ਇੱਕੋ ਜਿਹੇ ਲੱਗਦੇ ਹਨ। "
                             "ਧਿਆਨ ਨਾਲ ਦੇਖੋ ਅਤੇ ਦੱਸੋ, ਕਿਸ ਅੱਖਰ ਦੇ ਪੈਰ ਵਿੱਚ ਬਿੰਦੀ ਹੈ?"), pause=1))
    for ch, dotted_first in (("ਜ਼", False), ("ਗ਼", True), ("ਫ਼", False), ("ਖ਼", True)):
        pair = f"{ch}   {BASE[ch]}" if dotted_first else f"{BASE[ch]}   {ch}"
        s.append(dict(heading="ਬਿੰਦੀ ਕਿਸ ਦੇ ਪੈਰ ਵਿੱਚ ਹੈ?", big=pair, big_size=320, theme="leaf",
                      narration="ਦੱਸੋ, ਬਿੰਦੀ ਕਿਸ ਅੱਖਰ ਦੇ ਪੈਰ ਵਿੱਚ ਹੈ?", pause=3))
        s.append(dict(heading=L[ch]["name"], big=ch, big_size=380, theme="leaf",
                      text=f"{oblique(L[BASE[ch]]['name'])} ਪੈਰ ਬਿੰਦੀ", text_size=80,
                      narration=f"ਸ਼ਾਬਾਸ਼! ਇਹ ਹੈ {L[ch]['name']}। ਇਸ ਦੇ ਪੈਰ ਵਿੱਚ ਬਿੰਦੀ ਹੈ।", pause=1))
    return s + quiz_slides(qkey)


def review_slides(letters):
    names = ", ".join(L[c]["name"] for c in letters)
    return [dict(heading="ਆਓ ਦੁਹਰਾਈਏ", big=" ".join(letters), big_size=240, theme="sunny",
                 narration=f"ਆਓ ਦੁਹਰਾਈਏ। {names}। ਇੱਕ ਵਾਰ ਫੇਰ ਮੇਰੇ ਨਾਲ। {names}।", pause=2)]


def chart_slides():
    """The whole alphabet as on the book's ਪੈਂਤੀ ਅੱਖਰੀ page: 35 letters and the 6 pair-bindi letters,
    8 to a row."""
    allv = PAINTI + NEW
    rows = [allv[i:i + 8] for i in range(0, len(allv), 8)]
    names = "। ".join(", ".join(L[c]["name"] for c in PAINTI[i:i + 5]) for i in range(0, 35, 5))
    return [dict(heading="ਪੈਂਤੀ ਅੱਖਰੀ", big="\n".join(" ".join(r) for r in rows), big_size=130, line_gap=1.0,
                 theme="sky",
                 narration=(f"ਹੁਣ ਸਾਰੀ ਪੈਂਤੀ ਅੱਖਰੀ ਮੇਰੇ ਨਾਲ ਬੋਲੋ। {names}। "
                            "ਅਤੇ ਪੈਰ ਬਿੰਦੀ ਵਾਲੇ ਛੇ ਅੱਖਰ। " + ", ".join(L[c]["name"] for c in NEW) + "। ਸ਼ਾਬਾਸ਼!"),
                 pause=2)]


def build_part(i, title, span, groups):
    slides = [dict(heading=f"ਪੈਂਤੀ ਅੱਖਰੀ — {title}", big=" ".join(groups[0][0].split()[:3]), big_size=300,
                   text=span, text_size=80,
                   narration=(f"ਸਤ ਸ੍ਰੀ ਅਕਾਲ ਬੱਚਿਓ! "
                              f"ਪੈਂਤੀ ਅੱਖਰੀ, {title}। ਅੱਜ ਆਪਾਂ {span} ਸਿੱਖਾਂਗੇ।"), pause=1)]
    t = 0
    for letters, qkey in groups:
        if qkey == "ਪੈਰ ਬਿੰਦੀ":
            slides += pair_bindi_slides(letters.split(), qkey)
        else:
            for ch in letters.split():
                slides += letter_slides(L[ch], THEMES[t % 3])
                t += 1
            slides += quiz_slides(qkey)
        slides += review_slides(letters.split())
    if i == len(PARTS):
        slides += chart_slides()
        end = "ਸ਼ਾਬਾਸ਼ ਬੱਚਿਓ! ਤੁਸੀਂ ਸਾਰੀ ਪੈਂਤੀ ਅੱਖਰੀ ਸਿੱਖ ਲਈ। ਰੋਜ਼ ਅਭਿਆਸ ਕਰੋ। ਫਿਰ ਮਿਲਾਂਗੇ!"
        nxt = "ਤੁਸੀਂ ਸਾਰੀ ਪੈਂਤੀ ਅੱਖਰੀ ਸਿੱਖ ਲਈ!"
    else:
        nxt_title, nxt_span, _ = PARTS[i]
        end = f"ਸ਼ਾਬਾਸ਼ ਬੱਚਿਓ! ਅਗਲੇ ਭਾਗ ਵਿੱਚ ਆਪਾਂ {nxt_span} ਸਿੱਖਾਂਗੇ। ਫਿਰ ਮਿਲਾਂਗੇ!"
        nxt = f"ਅਗਲਾ: {nxt_title} — {nxt_span}"
    slides.append(dict(heading="ਸ਼ਾਬਾਸ਼ ਬੱਚਿਓ!", big="⭐", emoji="⭐", text=nxt, text_size=70,
                       narration=end, pause=2))
    for sl in slides:  # drop the letter-beside-picture layout's 'big' where an emoji has no letter
        if sl.get("big") == "⭐":
            sl.pop("big")
    first = groups[0][0].split()[0]
    last = groups[-1][0].split()[-1]
    chapter = dict(
        title=f"ਪੈਂਤੀ ਅੱਖਰੀ — {title}",
        theme="sunny",
        narration_language="pa",
        tts_engine="google",
        zoom=False,
        youtube_title=f"ਪੈਂਤੀ ਅੱਖਰੀ {title}: {span} | Punjabi Alphabet for Kids | Class 1",
        youtube_description=(
            f"ਪੈਂਤੀ ਅੱਖਰੀ — {title} ({span})। ਹਰ ਅੱਖਰ, ਤਸਵੀਰਾਂ ਵਾਲੇ ਸ਼ਬਦ ਅਤੇ ਅਭਿਆਸ।\n"
            f"Learn the Gurmukhi alphabet ({first} to {last}) with picture words "
            f"and practice quizzes. For Class 1 / UKG kids learning Punjabi.\n\n"
            "#PunjabiAlphabet #Gurmukhi #PaintiAkhri #Class1Punjabi #ManrajYuvrajStudies"),
        slides=slides,
    )
    folder = f"chapters/painti-part-{i}"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "chapter.yaml"), "w", encoding="utf-8") as f:
        f.write("# Generated by scripts/make_book_parts.py — edit that script, not this file.\n")
        yaml.safe_dump(chapter, f, allow_unicode=True, sort_keys=False, width=1000)
    print(folder, len(slides), "slides")


if __name__ == "__main__":
    for i, (title, span, groups) in enumerate(PARTS, 1):
        build_part(i, title, span, groups)
