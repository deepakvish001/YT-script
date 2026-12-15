# C1 — "Cyber pandemic" वाला वायरल दावा: क्या सच में UPI, WhatsApp सब hack? (fact-checked reel)

**Format:** 9:16 · ~75–85 sec · Hinglish VO · myth-buster (सच / गलत / आधा सच)
**Status:** 15 दिसंबर 2026 तक verified. Musk वाला rumor और Anthropic paper — दोनों पर publish से पहले एक बार ताज़ा खबर देख लेना।
**Rule (CLAUDE.md):** hype और doom दोनों से बचना। दावा सुनाओ, फिर सबूत।

---

## पहले: वायरल script में क्या सही है, क्या गलत (तुम्हारे काम का fact-check)

| वायरल दावा | सच क्या है |
|---|---|
| "RSA 2408" | नाम ही गलत है — असली नाम **RSA-2048** (2048-bit key)। |
| "दो prime numbers multiply करो तो एक बड़ा **prime** number आता है" (और "even") | **गलत।** दो primes का गुणा कभी prime नहीं होता — वो composite होता है, और odd primes का गुणा odd होता है। उस बड़े नंबर को तोड़कर दोनों primes निकालना (factoring) ही मुश्किल काम है। |
| "Private key = दो primes, public key = उनका गुणा" | **लगभग सही, थोड़ा simplified।** Public key में गुणनफल (n) + एक और नंबर होता है; private key उन primes से बनती है। |
| "आज के computer को तोड़ने में universe की उम्र से ज़्यादा लगेगा" | **मोटे तौर पर सही** (आम computers के लिए)। |
| "Elon Musk ने tweet किया कि RSA hack हो गया" | **आधा सच।** 29 नवंबर 2026 को Musk ने एक post पर reply किया: "I've heard this from a few people" — यानी **सुनी-सुनाई बात।** ना lab का नाम, ना सबूत। अब तक किसी ने 2048-bit RSA तोड़ने का कोई paper या सबूत public नहीं किया। |
| "America की AI lab ने RSA तोड़ दिया" | **कोई सबूत नहीं।** Unverified rumor। |
| "UPI, WhatsApp, Chrome — सब RSA से protected" | **आधा सच।** WhatsApp/Signal मुख्य रूप से elliptic-curve (Curve25519) इस्तेमाल करते हैं, RSA नहीं। Chrome, Signal जैसे बड़े platforms 2023–24 से quantum-safe layer (ML-KEM/Kyber) **hybrid** में जोड़ चुके हैं। और तुम्हारा password आम तौर पर server पर hash होकर रखा जाता है — RSA "password की तिजोरी" नहीं है। |
| "ML-KEM US govt ने लगाया" | **सही।** NIST ने अगस्त 2024 में इसे standard (FIPS 203) बनाया। |
| "Anthropic के models ML-KEM hack कर लेंगे" | **गलत/बहुत बढ़ा-चढ़ाकर।** 30 नवंबर 2026 को Anthropic ने lattice cryptography पर theoretical papers छापे। खुद Anthropic ने कहा: ये तरीका सिर्फ़ **बहुत बड़े key sizes** पर, **quantum computer** पर, पुराने तरीकों से तेज़ है — **असली इस्तेमाल वाले key sizes पर ये मौजूदा तरीकों से भी बहुत धीमा है**, और practical खतरा बनाने की कोशिश नाकाम रही। Experts (Chris Peikert): तोड़ने के लिए "galaxy जितना बड़ा, perfect computer" चाहिए। |
| "Nothing is safe, cyber pandemic आ गया" | **डर फैलाने वाला निष्कर्ष।** असली, सच्चा खतरा = भविष्य का बड़ा **quantum computer** + "अभी चुराओ, बाद में खोलो" (harvest now, decrypt later)। इसलिए दुनिया पहले से ML-KEM पर shift हो रही है। |

---

## 🎬 Reel script (VO + screen)

**[0–3s] HOOK** — `[screen: Musk का reply screenshot (blur नाम/handle नहीं, बस text) + बड़ा लाल "HACK?"]`
> "Elon Musk ने कहा — internet का ताला टूट गया?
> तुम्हारा UPI, WhatsApp... सब खतरे में?
> रुको। 60 सेकंड में सच सुनो।"

**[3–15s] ताला समझो** — `[2D line-art: दो छोटे नंबर × → एक बहुत बड़ा नंबर; उल्टा तीर पर "???"]`
> "Internet का एक बड़ा ताला है — **RSA-2048**।
> दो बड़े prime numbers लो, गुणा करो — एक पल में हो जाता है।
> लेकिन उस गुणनफल को देखकर वापस दोनों primes ढूँढना?
> आज के computer को इतना समय लगेगा कि सूरज बूढ़ा हो जाए।
> यही उसकी ताकत है।"

**[15–30s] Musk वाला सच** — `[text: "I've heard this from a few people" + stamp: "सुनी-सुनाई"]`
> "अब Musk ने क्या कहा?
> किसी ने post किया कि एक AI lab ने RSA तोड़ दिया।
> Musk का reply था — *'मैंने ये कुछ लोगों से सुना है।'*
> बस। ना lab का नाम, ना सबूत, ना कोई paper।
> सुनी-सुनाई बात को breaking news मत बनाओ।"

**[30–45s] Anthropic वाला सच** — `[gold keyword: ML-KEM → यानी quantum-proof ताला]`
> "फिर बात आई — Anthropic के AI ने नया ताला ML-KEM भी तोड़ दिया।
> सच ये है — Anthropic ने एक theoretical paper छापा।
> उनका तरीका सिर्फ़ बहुत बड़ी keys पर, और future के quantum computer पर, पुराने तरीकों से तेज़ है।
> असली इस्तेमाल वाली keys पर — ये पुराने तरीकों से भी धीमा है।
> Expert बोले: तोड़ने के लिए galaxy जितना computer चाहिए।"

**[45–65s] असली खतरा (डर नहीं, सच)** — `[timeline: "आज: data चोरी → कल: quantum computer से खोलो"]`
> "तो कोई खतरा नहीं? है — पर अलग।
> असली खतरा है future का बड़ा quantum computer।
> Google की 2025 की research कहती है — RSA-2048 तोड़ने के लिए करीब 10 लाख qubits चाहिए।
> आज की सबसे अच्छी machines उससे बहुत छोटी हैं।
> इसलिए चालाक hackers अभी data चुराकर रख सकते हैं — कल खोलने के लिए।
> और इसीलिए Chrome, Signal जैसे apps पहले से नया quantum-safe ताला लगा चुके हैं।"

**[65–80s] तुम क्या करो + CTA** — `[3 checklist icons]`
> "तुम्हारे लिए असली खतरा आज भी पुराना है — OTP share करना, fake link, कमज़ोर password।
> तो — OTP किसी को मत बताओ, 2-step verification ऑन करो, apps update रखो।
> Internet का ताला अभी टूटा नहीं है।
> लेकिन तुम्हारा OTP... एक call में टूट सकता है।
> किसी डराने वाले दोस्त को ये reel भेजो।"

---

## On-screen sources (description में)
- Musk reply (29 Nov 2026), unverified: [Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/elon-musk-says-heard-ai-183821101.html), [Gadget Review](https://www.gadgetreview.com/elon-musk-claims-hes-heard-a-frontier-ai-lab-may-have-broken-rsa-2048-security), [Cryptopolitan](https://www.cryptopolitan.com/musk-ai-lab-rsa-encryption/)
- Anthropic lattice papers (30 Nov 2026) और experts की प्रतिक्रिया: [Anthropic on X](https://x.com/AnthropicAI/status/2127538548119339339), [MIT Technology Review](https://www.technologyreview.com/2026/12/01/1150237/anthropics-bombshell-cryptography-breakthrough-is-kind-of-fine-actually/), [Al Jazeera](https://www.aljazeera.com/economy/2026/12/1/anthropic-unveils-algorithm-that-could-theoretically-break-post-quantum-enc)
- RSA-2048 के लिए <10 लाख qubits (Gidney, मई 2025): [arXiv 2505.15917](https://arxiv.org/abs/2505.15917), [Google Security Blog](https://blog.google/security/tracking-cost-of-quantum-factori/?hl=en)
- ML-KEM = NIST FIPS 203 (अगस्त 2024); Chrome/Signal का hybrid post-quantum rollout (2023–24) — public announcements.

## Visual rules
- Musk/किसी असली इंसान का AI चेहरा नहीं — सिर्फ़ text card।
- Style: black bg, gold keyword + तीर (`ai-channel/STYLE-code-reels.md`)।
- Title ideas: "Musk ने कहा RSA टूट गया? 60 सेकंड में सच" · "UPI-WhatsApp hack? Cyber pandemic का fact-check"
