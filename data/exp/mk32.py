# -*- coding: utf-8 -*-
import json, os

S = []

S.append({
 "h_ar":"الفكرة ببساطة","h_en":"The idea",
 "ar":[
  {"type":"p","t":"لا تُقيَّم الخيارات بتوقع اتجاه السعر، بل بإعادة بناء عائدها بمحفظة من الأصل نفسه والقرض. فإذا أمكن بناء محفظة تعطي العائد نفسه في كل حالة، وجب أن يكون سعر الخيار مساويًا لتكلفة تلك المحفظة، وإلا ظهر تحكيم."},
  {"type":"p","t":"والشجرة الثنائية تجعل هذا الحساب ممكنًا: نفترض حالتين للسعر في كل خطوة، ثم نحسب احتمالًا «محايدًا للمخاطرة» يجعل العائد المتوقع للأصل مساويًا للمعدل الخالي من المخاطر. وهذا الاحتمال ليس توقعًا، بل أداة حساب تنتج سعرًا خاليًا من المراجحة."},
  {"type":"calc","title":"الاحتمال المحايد للمخاطرة","lines":[
   ["π = (١ + r − d) ÷ (u − d)","—"],
   ["قيمة الخيار = [π × قيمة الصعود + (١ − π) × قيمة الهبوط] ÷ (١ + r)","—"],
   ["شرط الصلاحية: ٠ ≤ π ≤ ١","وإلا ظهر تحكيم في الشجرة"]]},
  {"type":"note","t":"القاعدة: في عالم محايد للمخاطرة ينمو كل أصل بالمعدل الخالي من المخاطر. ولهذا لا يظهر في الحساب أي عائد متوقع للسهم ولا أي علاوة مخاطرة، وهذا هو مصدر قوة النموذج."}],
 "en":[
  {"type":"p","t":"Options are not valued by forecasting the price direction but by replicating their payoff with a portfolio of the underlying and a loan. If a portfolio produces the same payoff in every state, the option must cost what that portfolio costs, or an arbitrage appears."},
  {"type":"p","t":"A binomial tree makes the arithmetic possible: assume two price states per step, then compute a risk-neutral probability that makes the asset's expected return equal the risk-free rate. That probability is not a forecast but a computational device that produces an arbitrage-free price."},
  {"type":"calc","title":"The risk-neutral probability","lines":[
   ["pi = (1 + r - d) / (u - d)","-"],
   ["Option value = [pi x the up value + (1 - pi) x the down value] / (1 + r)","-"],
   ["A validity condition: 0 is at most pi, and pi is at most 1","otherwise the tree allows arbitrage"]]},
  {"type":"note","t":"The rule: in a risk-neutral world every asset grows at the risk-free rate. That is why no expected share return and no risk premium appear in the arithmetic, and it is the source of the model's power."}]})

S.append({
 "h_ar":"المعادلات والعلاقات","h_en":"The relations",
 "ar":[
  {"type":"calc","title":"الأدوات","lines":[
   ["u = نسبة الصعود، d = نسبة الهبوط","—"],
   ["π = (١ + r − d) ÷ (u − d)","—"],
   ["نسبة التحوط (دلتا) = (قيمة الخيار صعودًا − هبوطًا) ÷ (السعر صعودًا − هبوطًا)","عدد الأسهم في المحفظة المماثلة"],
   ["الخيار الأوروبي = القيمة الحالية للعائد المتوقع بمحايد المخاطرة","—"],
   ["الخيار الأمريكي = الأكبر بين قيمة الاستمرار وقيمة الممارسة في كل عقدة","—"],
   ["تعادل الشراء والبيع: C − P = S − K ÷ (١ + r)^T","—"]]},
  {"type":"p","t":"ونسبة التحوط هي عدد الأسهم التي تماثل خيارًا واحدًا، وبها تُبنى المحفظة المماثلة: شراء دلتا من السهم والاقتراض بالباقي. وهي أيضًا أساس التحوط الديناميكي في إدارة المخاطر، لأن الدلتا تتغير مع تحرك السعر."},
  {"type":"p","t":"والفرق بين الأوروبي والأمريكي يظهر في الشجرة: الأوروبي يُقيَّم مرة واحدة بالنهاية، والأمريكي يُقيَّم في كل عقدة بمقارنة الاستمرار بالممارسة. فإذا كانت الممارسة أفضل في عقدة، توقف الحساب عندها وصارت القيمة هي قيمة الممارسة."},
  {"type":"note","t":"تعادل الشراء والبيع ليس معادلة حفظ بل اختبار: إن اختلفت قيمتك للخيار عن القيمة التي تعطيها المعادلة، فالحساب فيه خطأ. استخدمه دائمًا للتحقق."}],
 "en":[
  {"type":"calc","title":"The tools","lines":[
   ["u is the up factor and d the down factor","-"],
   ["pi = (1 + r - d) / (u - d)","-"],
   ["The hedge ratio (delta) = (the up value - the down value) / (the up price - the down price)","the number of shares in the replicating portfolio"],
   ["A European option = the present value of its risk-neutral expected payoff","-"],
   ["An American option = the larger of continuation and exercise value at each node","-"],
   ["Put-call parity: C - P = S - K / (1 + r)^T","-"]]},
  {"type":"p","t":"The hedge ratio is the number of shares that replicate one option, and it builds the replicating portfolio: buy delta shares and borrow the rest. It is also the basis of dynamic hedging in risk management, because delta moves as the price moves."},
  {"type":"p","t":"The European-American difference shows in the tree: a European is valued once at the end, an American at every node by comparing continuation with exercise. Where exercise wins at a node, the calculation stops there and that node's value is the exercise value."},
  {"type":"note","t":"Put-call parity is not a formula to memorize but a test: if your option value disagrees with what the parity relation implies, the arithmetic is wrong. Use it every time as a check."}]})

S.append({
 "h_ar":"مثال كامل: دورتان","h_en":"A full example: two periods",
 "ar":[
  {"type":"p","t":"السعر اليوم ١٠٠، وكل دورة مدتها سنة، u = ١٫٢، d = ٠٫٩، والمعدل الخالي من المخاطر ٥٪ لكل دورة. الاحتمال المحايد للمخاطرة = (١٫٠٥ − ٠٫٩) ÷ (١٫٢ − ٠٫٩) = ٠٫٥."},
  {"type":"calc","title":"الأسعار في الشجرة","lines":[
   ["اليوم","١٠٠"],
   ["بعد دورة: صعود ١٢٠، هبوط ٩٠","—"],
   ["بعد دورتين: ١٤٤ و١٠٨ و٨١","—"]]},
  {"type":"calc","title":"خيار شراء أوروبي بسعر ممارسة ١٠٠","lines":[
   ["العوائد في النهاية: ٤٤ و٨ و٠","—"],
   ["عقدة الصعود: (٠٫٥ × ٤٤ + ٠٫٥ × ٨) ÷ ١٫٠٥","٢٤٫٧٦٢"],
   ["عقدة الهبوط: (٠٫٥ × ٨ + ٠٫٥ × ٠) ÷ ١٫٠٥","٣٫٨١٠"],
   ["الجذر: (٠٫٥ × ٢٤٫٧٦٢ + ٠٫٥ × ٣٫٨١٠) ÷ ١٫٠٥","١٣٫٦٠٦"]]},
  {"type":"calc","title":"خيار بيع أوروبي بسعر ممارسة ١٠٠","lines":[
   ["العوائد في النهاية: ٠ و٠ و١٩","—"],
   ["عقدة الصعود","٠"],
   ["عقدة الهبوط: (٠٫٥ × ٠ + ٠٫٥ × ١٩) ÷ ١٫٠٥","٩٫٠٤٨"],
   ["الجذر: (٠٫٥ × ٠ + ٠٫٥ × ٩٫٠٤٨) ÷ ١٫٠٥","٤٫٣٠٩"]]},
  {"type":"calc","title":"التحقق بتعادل الشراء والبيع","lines":[
   ["C − P = ١٣٫٦٠٦ − ٤٫٣٠٩","٩٫٢٩٧"],
   ["S − K ÷ ١٫٠٥² = ١٠٠ − ٩٠٫٧٠٣","٩٫٢٩٧"],
   ["النتيجة: متطابقان","—"]]},
  {"type":"calc","title":"خيار البيع الأمريكي","lines":[
   ["عقدة الهبوط: الممارسة ١٠٠ − ٩٠ = ١٠ مقابل الاستمرار ٩٫٠٤٨","١٠٫٠٠٠"],
   ["عقدة الصعود: صفر","٠"],
   ["الجذر: (٠٫٥ × ٠ + ٠٫٥ × ١٠) ÷ ١٫٠٥","٤٫٧٦٢"],
   ["علاوة الممارسة المبكرة = ٤٫٧٦٢ − ٤٫٣٠٩","٠٫٤٥٣"]]},
  {"type":"note","t":"لاحظ أن الممارسة المبكرة كانت أفضل في عقدة واحدة فقط، وبهذا صار الخيار الأمريكي أغلى بـ٠٫٤٥٣. والخيار الأمريكي لا يكون دائمًا أغلى: خيار الشراء على سهم لا يوزع توزيعات لا يُمارَس مبكرًا، فتتساوى قيمتاه."}],
 "en":[
  {"type":"p","t":"The price today is 100, each period is one year, u is 1.2, d is 0.9, and the risk-free rate is 5% per period. The risk-neutral probability is (1.05 - 0.9) / (1.2 - 0.9) = 0.5."},
  {"type":"calc","title":"The prices on the tree","lines":[
   ["Today","100"],
   ["After one period: 120 up, 90 down","-"],
   ["After two periods: 144, 108 and 81","-"]]},
  {"type":"calc","title":"A European call at a strike of 100","lines":[
   ["The terminal payoffs: 44, 8 and 0","-"],
   ["The up node: (0.5 x 44 + 0.5 x 8) / 1.05","24.762"],
   ["The down node: (0.5 x 8 + 0.5 x 0) / 1.05","3.810"],
   ["The root: (0.5 x 24.762 + 0.5 x 3.810) / 1.05","13.606"]]},
  {"type":"calc","title":"A European put at a strike of 100","lines":[
   ["The terminal payoffs: 0, 0 and 19","-"],
   ["The up node","0"],
   ["The down node: (0.5 x 0 + 0.5 x 19) / 1.05","9.048"],
   ["The root: (0.5 x 0 + 0.5 x 9.048) / 1.05","4.309"]]},
  {"type":"calc","title":"Checked with put-call parity","lines":[
   ["C - P = 13.606 - 4.309","9.297"],
   ["S - K / 1.05^2 = 100 - 90.703","9.297"],
   ["The result: they match","-"]]},
  {"type":"calc","title":"The American put","lines":[
   ["The down node: exercise of 100 - 90 = 10 against a continuation of 9.048","10.000"],
   ["The up node: zero","0"],
   ["The root: (0.5 x 0 + 0.5 x 10) / 1.05","4.762"],
   ["The early exercise premium, 4.762 - 4.309","0.453"]]},
  {"type":"note","t":"Note that early exercise paid at only one node, and that alone made the American worth 0.453 more. An American is not always worth more: a call on a non-dividend share is never exercised early, so the two values coincide."}]})

S.append({
 "h_ar":"خيار على سعر الفائدة","h_en":"An interest rate option",
 "ar":[
  {"type":"p","t":"خيار سعر الفائدة يُقيَّم بالمنطق نفسه، لكن العائد يعتمد على السعر في العقدة لا على سعر أصل. نأخذ شجرة أسعار الفائدة من منحنى السوق، ونحسب العائد في كل عقدة، ثم نخصم بمحايد المخاطرة."},
  {"type":"calc","title":"مثال: سقف على سعر سنة","lines":[
   ["الشجرة: r₀ = ٤٪، r₁u = ٧٪، r₁d = ٥٪","—"],
   ["سعر الممارسة ٦٪، اسمي مليون، استحقاق ربع سنة","—"],
   ["العائد صعودًا: (٧٪ − ٦٪) × ٠٫٢٥ × ١ مليون","٢٬٥٠٠"],
   ["العائد هبوطًا: السعر ٥٪ أقل من ٦٪","صفر"],
   ["القيمة = (٠٫٥ × ٢٬٥٠٠ + ٠٫٥ × ٠) ÷ ١٫٠٤","١٬٢٠١٫٩٢"]]},
  {"type":"p","t":"وإذا كان الخيار على سعر الفائدة في الشجرة مقوَّمة إلى منحنى السوق، فالتقييم صالح؛ وإن كانت الشجرة غير مقوَّمة فالسعر الناتج لا معنى له، لأن الشجرة نفسها لا تُعيد إنتاج أسعار السوق."},
  {"type":"note","t":"الفرق الجوهري عن خيار السهم: عائد الخيار على السعر هو مبلغ نقدي يساوي الفرق بين السعر والممارسة مضروبًا في الاسمي وفي فترة الاستحقاق، ثم يُخصم بمعامل الخصم في العقدة نفسها. أما عائد خيار السهم فهو سعر الأصل ناقص الممارسة."}],
 "en":[
  {"type":"p","t":"An interest rate option is valued on the same logic, but its payoff depends on the rate at the node rather than on an asset price. Take a rate tree calibrated to the market curve, compute each node's payoff, then discount at the risk-neutral probability."},
  {"type":"calc","title":"A caplet on a one-year rate","lines":[
   ["The tree: r0 = 4%, r1u = 7%, r1d = 5%","-"],
   ["A strike of 6%, a notional of one million, a quarter-year accrual","-"],
   ["The up payoff: (7% - 6%) x 0.25 x 1 million","2,500"],
   ["The down payoff: the rate of 5% is below the 6% strike","zero"],
   ["The value, (0.5 x 2,500 + 0.5 x 0) / 1.04","1,201.92"]]},
  {"type":"p","t":"If the rate tree is calibrated to the market curve the valuation is valid; if the tree is not calibrated the resulting price means nothing, because the tree does not reproduce market prices in the first place."},
  {"type":"note","t":"The key difference from a share option: a rate option's payoff is a cash amount equal to the gap between the rate and the strike times the notional and the accrual period, then discounted by that node's factor. A share option's payoff is the asset price minus the strike."}]})

S.append({
 "h_ar":"التحكيم والتقلب","h_en":"Arbitrage and volatility",
 "ar":[
  {"type":"p","t":"التحكيم بالخيارات يظهر حين يخرج السعر عن العلاقات الثابتة: تعادل الشراء والبيع، أو حدود القيمة (لا يقل الخيار عن صفر ولا عن قيمته الجوهرية)، أو تكلفة المحفظة المماثلة. وأي خروج عن هذه الحدود قابل للاستغلال بمركزين متعاكسين بلا رأس مال صافٍ."},
  {"type":"calc","title":"اختبارات سريعة","lines":[
   ["C − P = S − K ÷ (١ + r)^T","تعادل الشراء والبيع"],
   ["C ≥ الأكبر بين (٠، S − K ÷ (١ + r)^T)","حد خيار الشراء"],
   ["P ≥ الأكبر بين (٠، K ÷ (١ + r)^T − S)","حد خيار البيع"],
   ["قيمة الخيار = تكلفة المحفظة المماثلة","تسعير التحكيم"]]},
  {"type":"p","t":"والتقلب في الشجرة يدخل عبر الفرق بين u وd: كلما اتسع الفرق ارتفعت قيمة الخيار. وهذا يعطي حدسًا مهمًا: من يشتري خيارًا يشتري تقلبًا، ومن يبيعه يبيع تقلبًا، وسعر الخيار هو ثمن ذلك التقلب."},
  {"type":"note","t":"وفي الاختبار: إن أعطت الشجرة احتمالًا محايدًا للمخاطرة سالبًا أو أكبر من واحد، فالفرق بين u وd غير متسق مع المعدل الخالي من المخاطر، ولا يوجد سعر خالٍ من المراجحة في تلك الشجرة."}],
 "en":[
  {"type":"p","t":"Option arbitrage appears when a price breaks a fixed relation: put-call parity, the value bounds that an option is neither negative nor below intrinsic value, or the cost of the replicating portfolio. Any breach can be exploited with two offsetting positions and no net capital."},
  {"type":"calc","title":"Quick tests","lines":[
   ["C - P = S - K / (1 + r)^T","put-call parity"],
   ["C is at least the larger of zero and S - K / (1 + r)^T","the call's bound"],
   ["P is at least the larger of zero and K / (1 + r)^T - S","the put's bound"],
   ["Option value = the cost of the replicating portfolio","arbitrage pricing"]]},
  {"type":"p","t":"Volatility enters the tree through the gap between u and d: a wider gap means a more valuable option. That gives a useful intuition: a buyer of an option buys volatility, a seller sells it, and the option's price is what that volatility costs."},
  {"type":"note","t":"As a check: if a tree produces a risk-neutral probability that is negative or above one, the gap between u and d is inconsistent with the risk-free rate, and no arbitrage-free price exists in that tree."}]})

S.append({
 "h_ar":"نقاط للحفظ","h_en":"Memory points",
 "ar":[
  {"type":"ul","items":["π = (١ + r − d) ÷ (u − d)، ويجب أن يكون بين صفر وواحد.","قيمة الخيار = القيمة الحالية للعائد المتوقع بمحايد المخاطرة.","دلتا = فرق قيم الخيار ÷ فرق أسعار الأصل.","الأوروبي يُقيَّم بالنهاية، والأمريكي يُقيَّم في كل عقدة.","الممارسة المبكرة تُقارن بالاستمرار في كل عقدة.","C − P = S − K ÷ (١ + r)^T للتحقق.","خيار الشراء على سهم بلا توزيعات لا يُمارَس مبكرًا.","التقلب يدخل عبر الفرق بين u وd.","خيار سعر الفائدة عائده فرق السعر × الاسمي × فترة الاستحقاق.","الشجرة غير المقوَّمة تعطي سعرًا بلا معنى.","π خارج النطاق يعني شجرة تسمح بالتحكيم.","التحوط الديناميكي يعيد ضبط الدلتا مع حركة السعر."]},
  {"type":"table","title":"أرقام المثال","head":["البند","القيمة"],"rows":[
   ["π","٠٫٥"],
   ["خيار الشراء الأوروبي","١٣٫٦٠٦"],
   ["خيار البيع الأوروبي","٤٫٣٠٩"],
   ["التحقق بالتعادل","٩٫٢٩٧"],
   ["خيار البيع الأمريكي","٤٫٧٦٢"],
   ["قيمة السقف على السعر","١٬٢٠١٫٩٢"]]}],
 "en":[
  {"type":"ul","items":["pi = (1 + r - d) / (u - d), and it must sit between zero and one.","Option value = the present value of the risk-neutral expected payoff.","Delta = the gap in option values / the gap in asset prices.","A European is valued at the end, an American at every node.","Early exercise is compared with continuation at each node.","C - P = S - K / (1 + r)^T as a check.","A call on a non-dividend share is never exercised early.","Volatility enters through the gap between u and d.","A rate option's payoff is the rate gap x notional x accrual.","An uncalibrated tree gives a meaningless price.","A pi outside the range means a tree that allows arbitrage.","Dynamic hedging resets delta as the price moves."]},
  {"type":"table","title":"The example figures","head":["Item","Value"],"rows":[
   ["pi","0.5"],
   ["The European call","13.606"],
   ["The European put","4.309"],
   ["The parity check","9.297"],
   ["The American put","4.762"],
   ["The caplet value","1,201.92"]]}]})

AR = {
 "title":"تقييم الحقوق المشروطة",
 "sub":"المستوى الثاني · المشتقات — النموذج الثنائي والاحتمال المحايد للمخاطرة، ونسبة التحوط، والأوروبي والأمريكي، وخيار سعر الفائدة، بمثال كامل من دورتين.",
 "tree":[
  {"t":"المبدأ","kids":["المحفظة المماثلة","الاحتمال المحايد","التحكيم","القيمة الحالية للعائد"]},
  {"t":"الأدوات","kids":["u و d","π","دلتا","تعادل الشراء والبيع"]},
  {"t":"الأوروبي والأمريكي","kids":["التقييم بالنهاية","الممارسة المبكرة","المقارنة","العلاوة"]},
  {"t":"أسعار الفائدة","kids":["شجرة الأسعار","العائد","الخصم","التقويم"]}],
 "mcq":[
  {"q":"π =","opts":["(١+r−d)÷(u−d)","(u−d)÷(١+r)","(١+r)÷(u−d)","(d−r)÷(u−d)"],"a":0,"why":"الاحتمال المحايد للمخاطرة."},
  {"q":"u=١٫٢ وd=٠٫٩ وr=٥٪. π:","opts":["٠٫٢٥","٠٫٥","٠٫٧٥","١٫٢٥"],"a":1,"why":"٠٫١٥ ÷ ٠٫٣."},
  {"q":"قيمة الخيار في الشجرة =","opts":["القيمة الحالية للعائد المتوقع بمحايد المخاطرة","العائد المتوقع بعوائد السهم","أعلى عائد","متوسط الأسعار"],"a":0,"why":"المنهج."},
  {"q":"دلتا =","opts":["فرق قيم الخيار ÷ فرق أسعار الأصل","فرق الأسعار ÷ فرق القيم","π × السعر","السعر ÷ الممارسة"],"a":0,"why":"نسبة التحوط."},
  {"q":"عوائد الشراء ٤٤ و٨ و٠ وπ=٠٫٥. عقدة الصعود:","opts":["٢٦","٢٤٫٧٦٢","٢٠","٣٫٨١"],"a":1,"why":"(٢٢+٤)÷١٫٠٥."},
  {"q":"قيمة خيار الشراء الأوروبي في المثال:","opts":["١٣٫٦٠٦","٢٤٫٧٦٢","٩٫٢٩٧","٤٫٣٠٩"],"a":0,"why":"(١٢٫٣٨١+١٫٩٠٥)÷١٫٠٥."},
  {"q":"قيمة خيار البيع الأوروبي:","opts":["٤٫٣٠٩","٩٫٠٤٨","١٣٫٦٠٦","٠"],"a":0,"why":"٤٫٥٢٤ ÷ ١٫٠٥."},
  {"q":"التحقق بالتعادل: C−P يجب أن يساوي","opts":["S − K÷(١+r)^T","S + K","K − S","صفر"],"a":0,"why":"تعادل الشراء والبيع."},
  {"q":"في عقدة الهبوط: الممارسة ١٠ والاستمرار ٩٫٠٤٨. نأخذ","opts":["الاستمرار","الممارسة","المتوسط","صفر"],"a":1,"why":"الأعلى للخيار الأمريكي."},
  {"q":"خيار الشراء الأمريكي على سهم بلا توزيعات:","opts":["أغلى من الأوروبي","يساوي الأوروبي","أرخص","لا قيمة له"],"a":1,"why":"لا فائدة من الممارسة المبكرة."},
  {"q":"التقلب في الشجرة يدخل عبر:","opts":["الفرق بين u وd","المعدل الخالي من المخاطر","السعر اليوم","سعر الممارسة"],"a":0,"why":"اتساع الفرق يرفع القيمة."},
  {"q":"π سالب أو أكبر من واحد يعني:","opts":["شجرة صحيحة","شجرة تسمح بالتحكيم","تقلبًا عاليًا","سعر ممارسة خاطئًا"],"a":1,"why":"عدم اتساق u وd مع r."}]}

EN = {
 "title":"Valuation of contingent claims",
 "sub":"Level II · Derivatives — the binomial model and the risk-neutral probability, the hedge ratio, European against American, and interest rate options, with a full two-period example.",
 "tree":[
  {"t":"The principle","kids":["The replicating portfolio","Risk-neutral probability","Arbitrage","Present value of the payoff"]},
  {"t":"The tools","kids":["u and d","pi","Delta","Put-call parity"]},
  {"t":"European and American","kids":["Valued at the end","Early exercise","The comparison","The premium"]},
  {"t":"Rates","kids":["The rate tree","The payoff","Discounting","Calibration"]}],
 "mcq":[
  {"q":"pi equals:","opts":["(1 + r - d) / (u - d)","(u - d) / (1 + r)","(1 + r) / (u - d)","(d - r) / (u - d)"],"a":0,"why":"The risk-neutral probability."},
  {"q":"u of 1.2, d of 0.9 and r of 5%. pi:","opts":["0.25","0.5","0.75","1.25"],"a":1,"why":"0.15 / 0.3."},
  {"q":"An option's value in the tree equals:","opts":["The present value of the risk-neutral expected payoff","The expected payoff at the share's return","The highest payoff","The average of the prices"],"a":0,"why":"The method."},
  {"q":"Delta equals:","opts":["The gap in option values / the gap in asset prices","The gap in prices / the gap in values","pi x the price","The price / the strike"],"a":0,"why":"The hedge ratio."},
  {"q":"Call payoffs of 44, 8 and 0 with pi at 0.5. The up node:","opts":["26","24.762","20","3.81"],"a":1,"why":"(22 + 4) / 1.05."},
  {"q":"The European call's value in the example:","opts":["13.606","24.762","9.297","4.309"],"a":0,"why":"(12.381 + 1.905) / 1.05."},
  {"q":"The European put's value:","opts":["4.309","9.048","13.606","0"],"a":0,"why":"4.524 / 1.05."},
  {"q":"The parity check: C - P must equal:","opts":["S - K / (1 + r)^T","S + K","K - S","Zero"],"a":0,"why":"Put-call parity."},
  {"q":"At the down node: exercise of 10 against a continuation of 9.048. We take:","opts":["Continuation","Exercise","The average","Zero"],"a":1,"why":"The higher value for an American."},
  {"q":"An American call on a non-dividend share is:","opts":["Worth more than the European","Equal to the European","Worth less","Worthless"],"a":1,"why":"Early exercise pays nothing."},
  {"q":"Volatility enters the tree through:","opts":["The gap between u and d","The risk-free rate","Today's price","The strike"],"a":0,"why":"A wider gap raises the value."},
  {"q":"A negative pi or one above one means:","opts":["A valid tree","A tree that allows arbitrage","High volatility","A wrong strike"],"a":1,"why":"u and d are inconsistent with r."}]}

out = {
 "slug":"cf2-32",
 "crumb_ar":"المستوى الثاني · المشتقات",
 "crumb_en":"Level II · Derivatives",
 "chips":[["الفكرة ببساطة","The idea"],["المعادلات","The relations"],["مثال كامل","Full example"],["خيار سعر الفائدة","Rate options"],["التحكيم والتقلب","Arbitrage"]],
 "sections":S,"ar":AR,"en":EN}

p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"cf2-32.json")
with open(p,"w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
print("written",p,os.path.getsize(p))
