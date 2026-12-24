<p align="center"><img alt="Wazifa" src="assets/readme-hero-ar.png" width="100%"></p>

<p align="center"><a href="README.md"><b>English</b></a></p>

<div dir="rtl">

# وظيفة (Wazifa)

**دوّر على شغل في مصر والخليج، بـ CV معمول لكل وظيفة.** وظيفة بيقرا الإعلان ويقولك بصراحة مناسب ليك ولا لأ، ويعمل CV بالعربي أو الإنجليزي يعدّي من الـ ATS، ويكتب الرسالة، ويجهزك للإنترفيو، ويتابع كل حاجة. مش بيقدّم ولا بيبعت ولا بيدفع: **إنت اللي بتدوس Apply.**

<p align="center"><img alt="مثال" src="assets/readme-demo.gif" width="100%"></p>

## التثبيت

اختار الأداة اللي بتستخدمها.

<img alt="خطوات التثبيت في تطبيق Claude" src="assets/readme-install-ar.png" width="100%">

<details open>
<summary><b>تطبيق Claude أو claude.ai (الأسهل، وعلى الخطة المجانية كمان)</b></summary>

1. افتح **Plugins** من القايمة الجانبية، وبعدها **Add** وبعدها **Add marketplace**. (في بعض حسابات الشغل هتلاقي **Customize** الأول، و **Plugins** جواها.)
2. الصق `itsmahmoodfathi/plugins` ووافق.
3. دوس **Add** جنب **wazifa**.
4. افتح شات جديد وقول **"set up my job search"**.

مش لاقي Add marketplace؟ نزّل `wazifa-plugin.zip` من [آخر إصدار](https://github.com/itsmahmoodfathi/wazifa/releases/latest) واختار **Upload plugin**.

</details>

<details>
<summary><b>Claude Code أو تبويب Code في تطبيق Claude</b></summary>

الصق السطر ده وهو هينزّل لوحده:

```
Install the plugin from https://github.com/itsmahmoodfathi/wazifa
```

وبعدها افتح session جديدة وقول **"set up my job search"**.

**على الويب (claude.ai/code):** الـ session الجديدة مش بتحتفظ بالإضافة لو ثبّتها جوه session تانية. ضيفها مرة واحدة لحسابك: افتح [claude.ai/customize/plugins](https://claude.ai/customize/plugins)، وضيف الـ marketplace ده: `itsmahmoodfathi/plugins`، وبعدها **wazifa**، وافتح session جديدة.

</details>

<details>
<summary><b>Codex وتطبيق ChatGPT على الكمبيوتر</b></summary>

```
codex plugin marketplace add itsmahmoodfathi/plugins
codex plugin add wazifa@itsmahmoodfathi
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

```
gemini extensions install https://github.com/itsmahmoodfathi/wazifa
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

```
copilot plugin marketplace add itsmahmoodfathi/plugins
copilot plugin install wazifa@itsmahmoodfathi
```

</details>

<details>
<summary><b>Cursor وأي أداة تانية</b></summary>

محتاج [Node.js](https://nodejs.org):

```
npx skills@latest add itsmahmoodfathi/wazifa
```

</details>

<details>
<summary><b>ChatGPT على الويب أو تطبيق Gemini</b></summary>

1. نزّل ملفات الـ skills من [آخر إصدار](https://github.com/itsmahmoodfathi/wazifa/releases/latest).
2. **ChatGPT:** فك الضغط، واعمل Project، وضيف ملفات `SKILL.md` ومعاها `guided-setup.md` من ملف الـ setup. **تطبيق Gemini** (حساب شخصي، من الكمبيوتر): افتح **Skills** وبعدها **Create** وبعدها **Upload** واختار الـ zip زي ما هو.
3. قول: **"امشي على ملف SKILL.md المناسب لطلبي"**.

</details>

## أول مرة تستخدم Claude Code؟

مش محتاج تعرف الـ terminal، ومش محتاج تعمل أي فولدر قبلها.

1. نزّل [تطبيق Claude](https://claude.com/download) على Windows أو Mac، وادخل بحساب عليه اشتراك مدفوع.
2. **على Windows بس:** نزّل [Git for Windows](https://git-scm.com/download/win)، وسيب كل الاختيارات زي ما هي، واقفل تطبيق Claude وافتحه تاني.
3. افتح تبويب **Code** واختار أي فولدر، مثلًا Documents.
4. الصق سطر التثبيت، ووافق لما يطلب يشغّل أمر، وافتح session جديدة لما يخلص.
5. قول **"set up my job search"**. هيعرض عليك كام اختيار، ويجهّز كل حاجة، ويقولك ترجع لها إزاي المرة الجاية.

## اختار مكانه

أول مرة قول **"set up my job search"** واختار اللي يناسبك. وتقدر تغيّره بعدين: قول **"change my setup"**.

| اختيارك | مناسب لمين | اللي بيحصل |
|---|---|---|
| **على جهازي** | أغلب الناس اللي معاها لابتوب | بيعمل فولدر ويشتغل جواه |
| **في مشروع AI** | الويب والموبايل | بيديك ملف واحد تضيفه لمشروع في Claude أو ChatGPT |
| **الاتنين** | لابتوب في البيت وموبايل برّه | الفولدر هو الأصل، والمشروع بياخد الملف |
| **في repository خاص أونلاين** | اللي بيستخدم GitHub أصلًا | بيحفظ الملفات هناك بعد موافقتك |
| **أجرّب بس** | تجربة سريعة | مفيش حاجة بتتحفظ |

الملفات فيها الـ CV بتاعك والمرتب اللي عايزه، فخلي المشروع أو الـ repository خاص بيك.

## تقدر تقول إيه

اتكلم عادي، بالعربي أو الإنجليزي.

| قول | تاخد |
|---|---|
| "جهّز لي البحث عن شغل" | فولدر خاص بيك من الـ CV بتاعك أو من أسئلة في 10 دقايق |
| "دوّر لي على وظايف" | قايمة مترتبة من Wuzzuf وBayt وLinkedIn وغيرهم، من غير تكرار ولا إعلانات مقفولة ولا نصب |
| "الوظيفة دي مناسبة ليا؟" | تقييم من 1 لـ 5، ودليل من الـ CV لكل شرط |
| "ظبّط الـ CV على الوظيفة دي" | ملف Word وPDF بالعربي أو الإنجليزي، متراجع للـ ATS، بمعلومات حقيقية بس |
| "اكتب رسالة للـ recruiter" | طلب ترشيح أو رسالة LinkedIn أو واتساب أو cover letter |
| "جهّزني للإنترفيو" | أسئلة متوقعة بإجابات من شغلك، وتدريب، وكلام المرتب |
| "إيه اللي عليا الأسبوع ده؟" | متابعة التقديمات ومواعيدها ومراجعة أسبوعية |
| "العرض ده نصب؟" | معلومات البلد والفيزا وعلامات النصب، بمصادر |

## معمول للسوق هنا

- **المواقع:** Wuzzuf وForasna وBayt وNaukriGulf وGulfTalent وLinkedIn وصفحات التوظيف في الشركات.
- **الشروط:** السعودة والتوطين، التراخيص المهنية، موقف التجنيد، السفر والفيزا.
- **الفلوس:** صافي ولا إجمالي، التأمينات، أشهر البونص، وباقات الخليج (سكن، مواصلات، تذاكر، نهاية خدمة).
- **كشف النصب:** رسوم الفيزا، طلب فلوس مقدمًا، عروض على الواتساب بس، ومكاتب غير مرخصة.
- **أي مهنة:** محاسبة، مبيعات، موارد بشرية، هندسة، تشغيل، بيانات، تسويق.

بتدوّر على شغل تكنولوجيا في أي مكان في العالم؟ [career-ops](https://github.com/career-ops-hq/career-ops) مشروع أكبر بكتير واختيار ممتاز. وظيفة صغير عن قصد، وفاهم المنطقة هنا.

## حدوده بصراحة

- بيقرا مواقع الوظايف زيك بالظبط. مش بيدخل بحسابك ولا بيلف على حدود المواقع، فساعات هتحتاج تلصق الإعلان بنفسك.
- معلومات البلاد بداية كويسة، مش استشارة قانونية. راجع المصدر والتاريخ.
- بياناتك بتفضل في فولدر خاص بيك، برا الـ repo ده. خليه خاص.

## حاجة مش شغالة؟

- الـ skill مش بتبدأ: افتح شات أو session **جديدة**.
- رسالة عن `git` على Windows: نزّل Git for Windows وافتح التطبيق تاني.
- أي حاجة تانية: [اكتب لي هنا](https://github.com/itsmahmoodfathi/wazifa/issues/new/choose) الأداة والجهاز والرسالة اللي ظهرت.

التحديث والتفاصيل في [الصفحة الإنجليزي](README.md#update). مجاني برخصة [MIT](LICENSE).

</div>
