# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"المعيار الثاني يحمي السوق نفسه لا العميل فقط. فكرته أن الأسعار لا تكون عادلة إلا إذا تساوى المتعاملون في الوصول إلى المعلومة، وأن حجم التداول لا يُصنع صناعة. ولهذا يُحرّم استخدام المعلومة الجوهرية غير العامة، ويُحرّم التلاعب بالسوق."},
  {"type":"table","title":"الفرعان","head":["الفرع","المعنى"],"rows":[
   ["أ — المعلومة الجوهرية غير العامة","لا تتداول ولا تُسبّب تداول غيرك بناءً عليها"],
   ["ب — التلاعب بالسوق","لا تُصطنع حجمًا ولا سعرًا ولا إشاعة"]]},
  {"type":"note","t":"قاعدة: المعيار لا يمنعك من أن تكون أذكى من السوق، بل من أن تكون داخل المعلومة. التحليل من معلومات عامة مسموح ومطلوب، والميزة غير العادلة هي الممنوعة."}],
 "en":[
  {"type":"p","t":"Standard II protects the market itself, not only the client. Its idea is that prices are fair only where participants have equal access to information, and that volume is not manufactured. It therefore prohibits using material nonpublic information and prohibits market manipulation."},
  {"type":"table","title":"The two subsections","head":["Subsection","The meaning"],"rows":[
   ["A, material nonpublic information","Do not trade, or cause others to trade, on it"],
   ["B, market manipulation","Do not fabricate volume, price or rumour"]]},
  {"type":"note","t":"The rule: the standard does not stop you being smarter than the market, but being inside the information. Analysis of public information is allowed and expected; an unfair edge is what is banned."}]})

S.append({
 "h_ar":"المعلومة الجوهرية غير العامة","h_en":"Material nonpublic information",
 "ar":[
  {"type":"calc","title":"اختباران قبل أي قرار","lines":[
   ["هل هي جوهرية؟","هل يغيّر معقولية المستثمر قراره أو السعر لو عرفها"],
   ["هل هي غير عامة؟","لم تُنشر ولم تصل إلى السوق بعد"],
   ["الاثنان معًا ← لا تداول","واحد فقط ← ليست محظورة بهذا المعيار"]]},
  {"type":"p","t":"ونظرية الفسيفساء تسمح بالجمع: تحليل معلومات عامة ومعلومات غير جوهرية غير عامة معًا للوصول إلى استنتاج. الفرق بين الفسيفساء والمخالفة أن الحجر الواحد في الفسيفساء ليس جوهريًا في نفسه، وأن الوصول إليه مشروع لا مخترق."},
  {"type":"table","title":"مصادر متكررة","head":["المصدر","القاعدة"],"rows":[
   ["اجتماع مع إدارة شركة","لا تسأل عن معلومات غير معلنة ولا تستخدمها"],
   ["خبراء الصناعة","تحقق أن الخبير غير ملتزم بواجب سرية"],
   ["محادثة عرضية داخل مقر الشركة","لا تتداول: الواجب قائم"],
   ["محادثة في مكان عام بلا واجب","الفسيفساء ممكنة بحذر"],
   ["بيانات بديلة","مسموحة إن كانت عامة أو غير جوهرية"],
   ["وسائل التواصل","ما يُنشر علنًا عام، وما يُرسل خاصًا ليس كذلك"]]},
  {"type":"note","t":"قاعدة الإجراء: حين تشك، ارفع الأمر إلى الالتزام وسجّله. السؤال المكتوب قبل التداول يحمي المهني، والتبرير المكتوب بعده لا يحميه."}],
 "en":[
  {"type":"calc","title":"Two tests before any decision","lines":[
   ["Is it material?","would a reasonable investor change the decision or would the price move if it were known"],
   ["Is it nonpublic?","it has not been disseminated and has not reached the market"],
   ["Both together means no trading","one alone is not barred by this standard"]]},
  {"type":"p","t":"The mosaic theory permits assembly: combining public information and nonmaterial nonpublic information to reach a conclusion. The line between mosaic and violation is that no single piece is material in itself, and that access to it was legitimate rather than misappropriated."},
  {"type":"table","title":"Frequent sources","head":["Source","The rule"],"rows":[
   ["A meeting with company management","Do not ask for undisclosed information or use it"],
   ["Industry experts","Confirm the expert carries no confidentiality duty"],
   ["An overheard conversation on company premises","Do not trade: the duty exists"],
   ["An overheard conversation in a public place with no duty","Mosaic is possible, with care"],
   ["Alternative data","Permitted where public or not material"],
   ["Social media","What is posted publicly is public, a private message is not"]]},
  {"type":"note","t":"A procedure rule: when in doubt, escalate to compliance and record it. A question written before trading protects the professional, and a justification written after does not."}]})

S.append({
 "h_ar":"التلاعب بالسوق","h_en":"Market manipulation",
 "ar":[
  {"type":"table","title":"صور التلاعب","head":["الصورة","المثال"],"rows":[
   ["تداول صوري","بيع وشراء بين طرفين متفقين لصنع حجم"],
   ["تثبيت السعر عند الإغلاق","تداولات في آخر دقائق لتحسين سعر إغلاق"],
   ["إشاعة ثم تداول","نشر خبر كاذب ثم المتاجرة بأثره"],
   ["ضخ وتفريغ","ترويج مكثف ثم بيع المركز"],
   ["طلب وهمي","أوامر تُلغى قبل التنفيذ لإيهام السوق بطلب"]]},
  {"type":"p","t":"والفرق بين التلاعب والاستراتيجية المشروعة في النية والوسيلة: إعادة شراء الشركة لأسهمها إجراء معلن ومشروع، وتثبيت السعر بتداولات خفية ليس كذلك. والمعيار ينظر إلى ما إذا كان الهدف هو خداع السوق لا تنفيذ قرار استثماري."},
  {"type":"p","t":"والإشاعة الكاذبة ليست تلاعبًا فقط إذا تداول صاحبها: من ينشر معلومة يعلم أنها غير صحيحة لتحريك سعر يخالف المعيار، ولو لم يتداول بنفسه، لأنه سبّب تداول غيره على أساس مضلل."},
  {"type":"note","t":"قاعدة الوقاية: احتفظ بسجل للأوامر والسبب، وفصل التداول عن النشر، وراجع الأنماط غير الطبيعية. التلاعب يُكتشف من النمط لا من الاعتراف."}],
 "en":[
  {"type":"table","title":"Forms of manipulation","head":["Form","Example"],"rows":[
   ["Wash trading","A sale and purchase between two agreeing parties to create volume"],
   ["Marking the close","Trades in the final minutes to improve the closing price"],
   ["Rumour then trade","Spreading false news and then trading on its effect"],
   ["Pump and dump","Heavy promotion followed by selling the position"],
   ["Spoofing","Orders cancelled before execution to suggest demand"]]},
  {"type":"p","t":"The line between manipulation and a legitimate strategy is in intent and means: a company buying back its own shares is a disclosed, lawful act, while quietly pinning a price with trades is not. The standard asks whether the purpose was to deceive the market rather than to execute an investment decision."},
  {"type":"p","t":"A false rumour is not only manipulation when its author trades: someone who spreads information they know to be untrue in order to move a price violates the standard even without trading, because they caused others to trade on a misleading basis."},
  {"type":"note","t":"A prevention rule: keep a record of orders and their reasons, separate trading from publishing, and review unusual patterns. Manipulation is found in the pattern, not in a confession."}]})

S.append({
 "h_ar":"حالات تطبيقية","h_en":"Applied situations",
 "ar":[
  {"type":"table","title":"ثماني حالات","head":["الحالة","الحكم","السبب"],"rows":[
   ["محلل يسمع في مصعد الشركة عن أرباح أفضل من المتوقع ويتداول","مخالفة","معلومة جوهرية غير عامة"],
   ["محلل يجمع بيانات مبيعات عامة وتقارير قطاع ويستنتج ضعف المنافس","لا مخالفة","فسيفساء من معلومات مشروعة"],
   ["وسيط ينفذ أوامر متطابقة بين حسابين متفقين","مخالفة","تداول صوري"],
   ["شركة تعلن برنامج إعادة شراء وتنفذه","لا مخالفة","معلن ومشروع"],
   ["محلل ينشر تغريدة عن عرض استحواذ يعلم أنه غير صحيح","مخالفة","إشاعة كاذبة"],
   ["خبير صناعة يكشف سرًا لصاحب عمل سابق","مخالفة على المستخدم","الواجب قائم على المصدر"],
   ["محلل يستخدم بيانات بطاقات ائتمان مجمّعة عامة","لا مخالفة عادةً","بيانات غير جوهرية أو عامة"],
   ["مدير يطلب من زميل تنفيذ صفقة على معلومة داخلية","مخالفة","سبّب تداول غيره"]]},
  {"type":"calc","title":"خطوات عند الشك","lines":[
   ["توقف عن التداول فورًا","—"],
   ["لا تنقل المعلومة لأحد","حتى داخل الشركة بلا سبب عمل"],
   ["سجّل ما سمعته ومتى","لحماية نفسك"],
   ["أبلغ الالتزام وانتظر القرار","—"]]},
  {"type":"note","t":"لاحظ أن المخالفة قد تقع بلا تداول: نقل المعلومة أو التسبب في تداول غيره يكفي. ولهذا يكون الصمت وسيلة حماية لا مجاملة."}],
 "en":[
  {"type":"table","title":"Eight situations","head":["Situation","The finding","The reason"],"rows":[
   ["An analyst hears in the company lift that earnings beat expectations and trades","A violation","Material nonpublic information"],
   ["An analyst assembles public sales data and sector reports to infer a rival's weakness","No violation","A mosaic of legitimate information"],
   ["A broker executes matching orders between two agreeing accounts","A violation","Wash trading"],
   ["A company announces a buyback and executes it","No violation","Disclosed and lawful"],
   ["An analyst posts about a takeover bid they know to be false","A violation","A false rumour"],
   ["An industry expert reveals a former employer's secret","A violation for the user","The duty rests on the source"],
   ["An analyst uses aggregated, public card data","Usually no violation","Not material or already public"],
   ["A manager asks a colleague to trade on inside information","A violation","Causing another to trade"]]},
  {"type":"calc","title":"Steps when in doubt","lines":[
   ["Stop trading at once","-"],
   ["Tell nobody, even internally, without a business reason","-"],
   ["Record what you heard and when","to protect yourself"],
   ["Escalate to compliance and wait for a decision","-"]]},
  {"type":"note","t":"Note that a violation can occur without trading: passing the information on or causing another to trade is enough. Silence is therefore a protective measure rather than a courtesy."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["المعيار الثاني: معلومة جوهرية غير عامة، وتلاعب بالسوق.","الجوهرية: هل تغيّر قرار المستثمر المعقول أو السعر.","غير العامة: لم تصل إلى السوق بعد.","نظرية الفسيفساء تسمح بالجمع من مصادر مشروعة.","الحجر الواحد في الفسيفساء ليس جوهريًا في نفسه.","الواجب على من تلقّى المعلومة من مصدر ملتزم بالسرية قائم.","نقل المعلومة أو التسبب في تداول غيره مخالفة بلا تداول.","التداول الصوري وتثبيت الإغلاق والطلب الوهمي صور من التلاعب.","الإشاعة الكاذبة مخالفة ولو بلا تداول.","إعادة الشراء المعلنة ليست تلاعبًا.","السؤال المكتوب قبل التداول يحمي، والتبرير بعده لا يحمي.","الصمت عن المعلومة إجراء حماية."]},
  {"type":"table","title":"خريطة سريعة","head":["الفرع","الكلمة المفتاحية"],"rows":[
   ["أ","جوهرية + غير عامة + فسيفساء"],
   ["ب","خداع الحجم أو السعر أو المعلومة"]]}],
 "en":[
  {"type":"ul","items":["Standard II: material nonpublic information and market manipulation.","Material means it would change a reasonable investor's decision or the price.","Nonpublic means it has not reached the market.","The mosaic theory allows assembly from legitimate sources.","No single piece in the mosaic is material in itself.","A duty exists for whoever receives information from a source bound by confidentiality.","Passing it on or causing another to trade is a violation without trading.","Wash trades, marking the close and spoofing are forms of manipulation.","A false rumour is a violation even without trading.","A disclosed buyback is not manipulation.","A question written before trading protects; a justification after does not.","Silence about the information is a protective step."]},
  {"type":"table","title":"A quick map","head":["Subsection","The keyword"],"rows":[
   ["A","Material + nonpublic + mosaic"],
   ["B","Deceiving volume, price or information"]]}]})

AR = {
 "title":"دليل المعيار الثاني: سلامة أسواق المال",
 "sub":"المستوى الثاني · الأخلاق — المعلومة الجوهرية غير العامة ونظرية الفسيفساء ومصادرها، والتلاعب بالسوق صوره وحدوده، مع حالات تطبيقية. الوصف بصياغتنا والنص الرسمي من وثيقة المعهد.",
 "tree":[
  {"t":"المعلومة","kids":["الجوهرية","غير العامة","الفسيفساء","المصادر"]},
  {"t":"الواجب","kids":["لا تداول","لا نقل","لا تسبب","الإبلاغ"]},
  {"t":"التلاعب","kids":["صوري","تثبيت الإغلاق","إشاعة","ضخ وتفريغ"]},
  {"t":"الحدود","kids":["إعادة شراء معلنة","بيانات عامة","تحليل مشروع"]}],
 "mcq":[
  {"q":"المعيار الثاني يحمي:","opts":["سلامة السوق","العميل فقط","صاحب العمل","المُصدر"],"a":0,"why":"سلامة أسواق المال."},
  {"q":"المعلومة المحظورة:","opts":["جوهرية وغير عامة معًا","جوهرية فقط","غير عامة فقط","عامة"],"a":0,"why":"الشرطان معًا."},
  {"q":"نظرية الفسيفساء تسمح:","opts":["الجمع من مصادر مشروعة","استخدام السر","التداول على تسريب","نقل المعلومة"],"a":0,"why":"كل حجر غير جوهري."},
  {"q":"من يسمع معلومة داخل مقر الشركة:","opts":["لا يتداول","يتداول بحذر","ينقلها","يتداول بعد يوم"],"a":0,"why":"الواجب قائم."},
  {"q":"نقل المعلومة لزميل ليتداول:","opts":["مخالفة ولو لم تتداول أنت","لا شيء","مباح داخليًا","مخالفة بسيطة"],"a":0,"why":"التسبب في تداول غيره."},
  {"q":"التداول الصوري:","opts":["بيع وشراء بين طرفين متفقين","شراء كبير معلن","إعادة شراء","تحوط"],"a":0,"why":"صنع حجم زائف."},
  {"q":"تثبيت سعر الإغلاق:","opts":["تداولات آخر الجلسة لتحسين الإغلاق","إعلان نتائج","شراء طويل الأجل","تحوط"],"a":0,"why":"صورة من التلاعب."},
  {"q":"إعادة شراء معلنة ومشروعة:","opts":["ليست تلاعبًا","تلاعب","محظورة","تحريف"],"a":0,"why":"معلنة وتهدف لتنفيذ قرار."},
  {"q":"الإشاعة الكاذبة:","opts":["مخالفة ولو بلا تداول","مباحة","مخالفة فقط مع التداول","لا علاقة"],"a":0,"why":"تسبب تداول غيره."},
  {"q":"بيانات بديلة عامة:","opts":["مسموحة عادةً","محظورة دائمًا","سرية","تلاعب"],"a":0,"why":"عامة أو غير جوهرية."},
  {"q":"عند الشك:","opts":["توقف وأبلغ الالتزام","تداول بحذر","اسأل زميلًا","انتظر"],"a":0,"why":"الإجراء الوقائي."},
  {"q":"التبرير المكتوب بعد التداول:","opts":["لا يحمي","يحمي","مطلوب","يكفي"],"a":0,"why":"السؤال قبل التداول هو الحماية."}]}

EN = {
 "title":"Guidance for Standard II: integrity of capital markets",
 "sub":"Level II · Ethics — material nonpublic information and the mosaic theory, the sources it comes from, and market manipulation in its forms and limits, with applied situations. Our own wording; the official text is the institute's document.",
 "tree":[
  {"t":"Information","kids":["Material","Nonpublic","The mosaic","Sources"]},
  {"t":"The duty","kids":["Do not trade","Do not pass on","Do not cause","Report"]},
  {"t":"Manipulation","kids":["Wash trades","Marking the close","Rumour","Pump and dump"]},
  {"t":"The limits","kids":["A disclosed buyback","Public data","Legitimate analysis"]}],
 "mcq":[
  {"q":"Standard II protects:","opts":["The integrity of the market","The client only","The employer","The issuer"],"a":0,"why":"Market integrity."},
  {"q":"Barred information is:","opts":["Material and nonpublic together","Material only","Nonpublic only","Public"],"a":0,"why":"Both conditions."},
  {"q":"The mosaic theory allows:","opts":["Assembly from legitimate sources","Using a secret","Trading on a leak","Passing information on"],"a":0,"why":"No single piece is material."},
  {"q":"Someone who overhears information on company premises:","opts":["Does not trade","Trades with care","Passes it on","Trades a day later"],"a":0,"why":"The duty exists."},
  {"q":"Passing information to a colleague to trade:","opts":["A violation even if you do not trade","Nothing","Permitted internally","A minor violation"],"a":0,"why":"Causing another to trade."},
  {"q":"Wash trading is:","opts":["A sale and purchase between two agreeing parties","A large disclosed purchase","A buyback","A hedge"],"a":0,"why":"It creates false volume."},
  {"q":"Marking the close is:","opts":["Trading at the session's end to improve the close","Announcing results","A long-term purchase","A hedge"],"a":0,"why":"A form of manipulation."},
  {"q":"A disclosed, lawful buyback is:","opts":["Not manipulation","Manipulation","Banned","Misrepresentation"],"a":0,"why":"It is disclosed and executes a decision."},
  {"q":"A false rumour is:","opts":["A violation even without trading","Permitted","A violation only with trading","Unrelated"],"a":0,"why":"It causes others to trade."},
  {"q":"Public alternative data is:","opts":["Usually permitted","Always banned","Confidential","Manipulation"],"a":0,"why":"Public or not material."},
  {"q":"When in doubt:","opts":["Stop and tell compliance","Trade with care","Ask a colleague","Wait"],"a":0,"why":"The protective step."},
  {"q":"A justification written after trading:","opts":["Does not protect you","Protects you","Is required","Suffices"],"a":0,"why":"The question before trading is the protection."}]}

out = {
 "slug":"cf2-45",
 "crumb_ar":"المستوى الثاني · الأخلاق والمعايير",
 "crumb_en":"Level II · Ethics and standards",
 "chips":[["الفكرة ببساطة","The idea"],["المعلومة الجوهرية","Information"],["التلاعب","Manipulation"],["حالات تطبيقية","Situations"],["نقاط للحفظ","Memory points"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-45.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
