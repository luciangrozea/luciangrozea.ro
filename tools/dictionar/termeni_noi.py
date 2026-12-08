# Termeni pentru Dicționarul AI (RO + EN), folosiți de adauga_termeni.py.
# Termenii care există deja în pagină sunt ignorați, deci lista poate rămâne cum e:
# adaugă doar un bloc dict(...) nou la final.
#
# Câmpuri:
#   after  – id-ul (RO) termenului după care se inserează, ex. "inferenta"
#   ro_id  – id-ul în pagina română (apare în link: /dictionar-ai/#ro_id)
#   en_id  – id-ul în pagina engleză (/en/ai-dictionary/#en_id)
#   svg    – numele ilustrației din ilustratii.py (cheia din BUILDERS)
#   ro/en  – name (titlu), sub (subtitlu, poate fi ""), d (definiție),
#            a (explicația „pe înțelesul tuturor”), e (exemplu), alt (descrierea imaginii)
#   ro.see – id-urile RO ale termenilor de la „Vezi și”

TERMS = [
  dict(
    after="inferenta", ro_id="model-de-rationament", en_id="reasoning-model", svg="reasoning",
    ro=dict(
      name="Model de raționament", sub="Reasoning model · „gândire” pas cu pas",
      d="Un model AI care, înainte să dea răspunsul final, „gândește” mai întâi: împarte problema în pași, încearcă variante și își verifică socotelile. Durează mai mult, dar greșește mai rar la problemele grele.",
      a="Gândește-te la un elev la teza de matematică. Un model obișnuit scrie rezultatul direct pe foaie, din prima. Un model de raționament lucrează întâi pe ciornă: notează datele, încearcă o metodă, observă o greșeală, o ia de la capăt și abia apoi trece răspunsul curat pe foaie. Ciorna nu ți se arată mereu, dar face toată diferența.",
      e="În multe aplicații AI găsești un buton precum „Thinking” sau „Gândire extinsă”. Dacă îl activezi și întrebi „Am 3 cutii cu câte 12 ouă și am spart 5. Câte omlete de câte 3 ouă pot face?”, modelul își notează pașii (36 de ouă, minus 5, rămân 31, împărțit la 3) și răspunde corect: 10 omlete și un ou rămas. Merită folosit pentru calcule, planificări și probleme de logică, nu și pentru întrebări simple, unde doar te face să aștepți.",
      alt="Un robot cu o ciornă pe care sunt trei pași bifați, care duc la răspunsul final.",
      see=["inferenta", "prompt", "halucinatie"]),
    en=dict(
      name="Reasoning model", sub="Step-by-step “thinking”",
      d="An AI model that “thinks” before giving its final answer: it breaks the problem into steps, tries different approaches and double-checks its work. It takes longer, but makes fewer mistakes on hard problems.",
      a="Think of a student taking a maths exam. A regular model writes the result straight onto the answer sheet. A reasoning model works on scrap paper first: it writes down the facts, tries a method, spots a mistake, starts again, and only then copies a clean answer onto the sheet. You don't always get to see the scrap paper, but it makes all the difference.",
      e="Many AI apps have a button such as “Thinking” or “Extended thinking”. Turn it on and ask “I have 3 boxes of 12 eggs and broke 5. How many 3-egg omelettes can I make?” The model writes down its steps (36 eggs, minus 5, leaves 31, divided by 3) and gets it right: 10 omelettes with one egg left over. It's worth using for calculations, planning and logic problems, but not for simple questions, where it only makes you wait.",
      alt="A robot with scrap paper showing three ticked steps that lead to the final answer.")),

  dict(
    after="rag", ro_id="model-deschis", en_id="open-weights-model", svg="open",
    ro=dict(
      name="Model deschis", sub="Open-weights · Open-source model",
      d="Un model AI ai cărui parametri sunt publicați, așa că oricine îl poate descărca, rula pe propriul calculator sau server și adapta. Opusul lui este modelul închis, pe care îl poți folosi doar prin aplicația sau serviciul firmei care l-a creat.",
      a="Un model închis e ca felul tău preferat de la un restaurant: îl poți comanda oricând, dar rețeta rămâne secretă și depinzi de restaurant. Un model deschis e ca o rețetă publicată într-o carte de bucate: o gătești în bucătăria ta, o modifici după gust și nimeni nu vede ce pui în farfurie.",
      e="Llama (de la Meta), Mistral, Qwen sau DeepSeek sunt modele deschise: o firmă le poate rula pe serverele proprii, ca datele clienților să nu plece nicăieri. ChatGPT, Claude și Gemini sunt modele închise, pe care le folosești prin aplicație sau prin internet. Modelele deschise mai mici pot rula chiar și pe un laptop, cu programe gratuite precum Ollama sau LM Studio.",
      alt="Stânga: un laptop pe care rulează un robot, pe calculatorul tău. Dreapta: un nor închis cu lacăt, accesibil doar prin aplicație.",
      see=["parametri", "fine-tuning", "model"]),
    en=dict(
      name="Open-weights model", sub="Open-source model",
      d="An AI model whose parameters are published, so anyone can download it, run it on their own computer or server and adapt it. The opposite is a closed model, which you can only use through the app or service of the company that made it.",
      a="A closed model is like your favourite dish at a restaurant: you can order it any time, but the recipe stays secret and you depend on the restaurant. An open model is like a recipe published in a cookbook: you cook it in your own kitchen, tweak it to your taste, and nobody sees what's on your plate.",
      e="Llama (from Meta), Mistral, Qwen and DeepSeek are open models: a company can run them on its own servers, so customer data never leaves the building. ChatGPT, Claude and Gemini are closed models that you use through an app or over the internet. Smaller open models can even run on a laptop, with free programs such as Ollama or LM Studio.",
      alt="Left: a laptop running a robot, on your own computer. Right: a locked cloud, available only through an app.")),

  dict(
    after="model-deschis", ro_id="tool-use", en_id="tool-use", svg="tools",
    ro=dict(
      name="Tool use și MCP", sub="Folosirea uneltelor · Model Context Protocol",
      d="Capacitatea unui model AI de a folosi unelte externe: să caute pe internet, să citească un fișier, să facă un calcul sau să trimită un e-mail. MCP (Model Context Protocol) este un standard deschis prin care orice aplicație își poate conecta uneltele la un asistent AI.",
      a="Un LLM singur e ca un angajat foarte deștept, închis într-o cameră fără telefon și fără calculator: poate răspunde doar din ce știe deja. Tool use înseamnă să-i dai acces la unelte. Iar MCP e ca o priză universală: în loc ca fiecare unealtă să aibă alt fel de ștecher, toate se conectează la fel, la orice asistent AI.",
      e="Întrebi un asistent AI „Ce vreme va fi mâine la Cluj?”. Modelul nu are de unde să știe din memorie, așa că apelează o unealtă de prognoză meteo, primește datele și îți formulează răspunsul. Prin MCP, același asistent se poate conecta la calendarul tău, la documentele din cloud sau la un magazin online, fără ca cineva să scrie cod special pentru fiecare combinație.",
      alt="Un robot conectat printr-o priză «MCP» la patru unelte: internet, fișiere, e-mail și calendar.",
      see=["agent-ai", "rag", "llm"]),
    en=dict(
      name="Tool use and MCP", sub="Model Context Protocol",
      d="An AI model's ability to use external tools: search the web, read a file, run a calculation or send an email. MCP (Model Context Protocol) is an open standard that lets any app plug its tools into an AI assistant.",
      a="An LLM on its own is like a very smart employee locked in a room with no phone and no computer: it can only answer from what it already knows. Tool use means giving it access to tools. And MCP is like a universal plug: instead of every tool having a different kind of connector, they all plug in the same way, into any AI assistant.",
      e="You ask an AI assistant “What will the weather be like in Cluj tomorrow?” The model can't know that from memory, so it calls a weather-forecast tool, gets the data and writes you an answer. With MCP, the same assistant can connect to your calendar, your cloud documents or an online shop, without anyone writing custom code for every combination.",
      alt="A robot connected through an «MCP» plug to four tools: web, files, email and calendar.")),

  dict(
    after="bias", ro_id="deepfake", en_id="deepfake", svg="deepfake",
    ro=dict(
      name="Deepfake", sub="Fals realist generat cu AI",
      d="O imagine, un videoclip sau o înregistrare audio falsă, creată cu AI, care imită foarte realist chipul sau vocea unei persoane reale, ca să pară că a spus sau a făcut lucruri pe care nu le-a spus sau făcut niciodată.",
      a="E ca o mască perfectă, care copiază nu doar fața cuiva, ci și vocea, gesturile și felul în care vorbește. Altădată, o astfel de mască cerea un studio de film. Acum pot fi suficiente câteva fotografii și câteva secunde de înregistrare.",
      e="Escrocheria clasică: primești un apel cu vocea unei rude care spune că a avut un accident și are nevoie urgent de bani. Vocea poate fi clonată cu AI dintr-un clip de pe rețelele sociale. Cum te protejezi: închide și sună tu persoana la numărul pe care îl știi, stabilește în familie un „cuvânt secret” și fii sceptic cu videoclipurile șocante cu persoane publice până nu le confirmă o sursă de încredere.",
      alt="Două portrete aproape identice, fiecare cu unda lui de voce: unul real, celălalt fals, marcat cu un semn de întrebare.",
      see=["ai-generativ", "multimodal", "aliniere"]),
    en=dict(
      name="Deepfake", sub="Realistic AI-generated fake",
      d="A fake image, video or audio recording made with AI that imitates a real person's face or voice so realistically that it seems they said or did things they never actually said or did.",
      a="It's like a perfect mask that copies not just someone's face, but also their voice, their gestures and the way they talk. Such a mask used to need a film studio. Now a few photos and a few seconds of recorded speech can be enough.",
      e="The classic scam: you get a call in a relative's voice saying they've had an accident and urgently need money. The voice can be cloned with AI from a social media clip. How to protect yourself: hang up and call the person back on the number you know, agree on a “secret word” within your family, and be sceptical of shocking videos of public figures until a trusted source confirms them.",
      alt="Two almost identical portraits, each with its own voice wave: one real, the other fake, marked with a question mark.")),

  dict(
    after="aliniere", ro_id="agi", en_id="agi", svg="agi",
    ro=dict(
      name="AGI", sub="Artificial General Intelligence · Inteligență artificială generală",
      d="Un AI ipotetic, care ar putea învăța și face aproape orice activitate intelectuală la nivelul unui om sau peste, în orice domeniu, nu doar în sarcinile pentru care a fost pregătit. Încă nu există, iar specialiștii nu sunt de acord nici când ar putea apărea, nici cum ne-am da seama sigur că a apărut.",
      a="AI-ul de azi seamănă cu niște specialiști geniali, dar îngust specializați: unul scrie excelent, altul recunoaște imagini, altul joacă șah mai bine decât orice om. AGI ar fi ca un om foarte capabil, care poate deveni pe rând bucătar, avocat, mecanic sau profesor, învățând singur fiecare meserie, la fel ca noi.",
      e="Când conducerea unei companii de AI spune „ne apropiem de AGI”, merită să te întrebi ce înțelege exact prin asta, pentru că nu există o definiție acceptată de toată lumea. Termenul apare des în știri și în dezbaterile despre siguranța AI: cu cât un sistem e mai general și mai capabil, cu atât devine mai important să fie bine aliniat.",
      alt="Stânga: un robot cu o singură unealtă, AI-ul de azi. Dreapta: un robot înconjurat de multe unelte și meserii, AGI.",
      see=["inteligenta-artificiala", "aliniere", "agent-ai"]),
    en=dict(
      name="AGI", sub="Artificial General Intelligence",
      d="A hypothetical AI that could learn and do almost any intellectual task at a human level or beyond, in any field, not just the tasks it was trained for. It doesn't exist yet, and experts disagree both on when it might arrive and on how we would know for sure that it has.",
      a="Today's AI is like a group of brilliant but narrow specialists: one writes superbly, another recognises images, another plays chess better than any human. AGI would be like a very capable person who could become a cook, a lawyer, a mechanic or a teacher in turn, learning each job on their own, just like we do.",
      e="When the head of an AI company says “we're getting close to AGI”, it's worth asking what exactly they mean, because there's no definition everyone agrees on. The term comes up often in the news and in debates about AI safety: the more general and capable a system becomes, the more important it is that it's well aligned.",
      alt="Left: a robot with a single tool, today's AI. Right: a robot surrounded by many tools and skills, AGI.")),
]

# Etichete text din ilustrații
LABELS = {
  "ro": dict(draft="ciornă", step="pasul", answer="răspuns", open="deschis", closed="închis",
             yourpc="pe calculatorul tău", apponly="doar prin aplicație", plug="priză universală",
             real="real", fake="fals?", today="AI de azi", agi="AGI?"),
  "en": dict(draft="scrap paper", step="step", answer="answer", open="open", closed="closed",
             yourpc="on your computer", apponly="app only", plug="universal plug",
             real="real", fake="fake?", today="AI today", agi="AGI?"),
}
