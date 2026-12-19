# البروتوكول

تجميع الالتزامات متاح بالفعل في **[CLC App الذي يعمل حاليًا](https://cosmolocal.credit)**، والذي تطوّره وتشغّله [Grassroots Economics Foundation](https://grassecon.org). توضح هذه الصفحة البروتوكول الذي تقوم عليه الخدمة.

يشرح **بروتوكول تجميع الالتزامات (CPP)** كيف تختار الصناديق المستقلة في حوكمتها القسائم، وتنشر قواعد التبادل، وتتيح التبادل. ويستخدم الحامل القسيمة لاحقًا لدى الجهة المصدرة للحصول على السلع أو الخدمات الموعودة. هذه خطوات منفصلة، ولكل منها مسؤولياتها.

يشرح هذا الموقع هذه المفاهيم وكيفية استخدام CLC App. وتُعد [وثائق برمجيات CLC](https://software.cosmolocal.credit/) المرجع المعتمد لتفاصيل التنفيذ البرمجي والعقود وواجهات API والنشر والتشغيل. وهي متاحة حاليًا بالإنجليزية.

ابدأ بـ[المفاهيم والمصطلحات](/ar/introduction/concepts) للتعرّف على المصطلحات المشتركة. وتصف [الورقة البيضاء](/ar/white-paper) الخدمة القائمة وتحدد بصورة منفصلة مقترحات التطوير المستقبلي.

للتفاصيل الحالية حول الوصول إلى الحساب وظهور الملف وصلاحيات الإدراج والمراسلة، استخدم أدلة البرمجيات بشأن [المصادقة](https://software.cosmolocal.credit/core-api/authentication) و[الموارد وإمكانية الاطلاع](https://software.cosmolocal.credit/core-api/resources-and-visibility) و[المراسلة](https://software.cosmolocal.credit/core-api/messaging). تقيد حدود الائتمان الحالية المبادلات الواردة؛ وقد ترفع المساهمات العادية الرصيد فوق العتبة. يشرح [مرجع الصناديق](https://software.cosmolocal.credit/contracts/pools#credit-limits-and-direct-contributions) الفرق.

## نمط النشر

يمكن لمجتمعات ومؤسسات مختلفة تشغيل برمجيات متوافقة وفق قواعدها الخاصة. وتدير Grassroots Economics Foundation [CLC App العام](https://cosmolocal.credit). وينبغي توضيح المشغلين والعقود والجهات المسؤولة في كل نشر.

لعناوين العقود وإرشادات النشر وكيفية التحقق من المالكين وصلاحيات الترقية، راجع [النشر والتحقق](https://software.cosmolocal.credit/contracts/deployments). ولتشغيل الخدمات الداعمة، ابدأ بصفحة [CLC Core API](https://software.cosmolocal.credit/core-api/).

## خريطة المكونات

استخدم مرجع البرمجيات للموضوعات التالية:

| الموضوع | وثائق البرمجيات المعتمدة |
| --- | --- |
| إنشاء القسائم ومعروضها وانتهاء صلاحيتها | [القسائم](https://software.cosmolocal.credit/contracts/vouchers) |
| إعداد الصناديق والإيداع والسحب والتحكم | [الصناديق](https://software.cosmolocal.credit/contracts/pools) |
| حساب أسعار التبادل | [وحدات التسعير (Quoter)](https://software.cosmolocal.credit/contracts/quoters) |
| تنفيذ المبادلات والرسوم وسجلات المعاملات | [تسعير المبادلات وتسويتها](https://software.cosmolocal.credit/contracts/swaps) |
| التبادل عبر عدة صناديق | [التوجيه](https://software.cosmolocal.credit/contracts/routing) |
| الاكتشاف والعقود الداعمة | [السجلات والأدوات](https://software.cosmolocal.credit/contracts/registries) |
| طلبات API واستجاباتها | [مرجع OpenAPI](https://software.cosmolocal.credit/core-api/reference) |
| إعدادات الخدمات الخلفية والتوجيه | [الإعدادات](https://software.cosmolocal.credit/core-api/configuration) |

## التبادل الموجه على مستوى التطبيق

يمكن للتطبيق مساعدة المشارك على التبادل عبر عدة صناديق عند توفر مسار مناسب. يراجع المشارك عرض السعر ويأذن بالتبادل. ويحتفظ كل صندوق بقواعده وأطرافه المسؤولة.

راجع [المسارات والمسؤوليات](/ar/protocol/network) لفهم ما يعنيه ذلك للمشاركين، و[التنفيذ البرمجي للتوجيه](https://software.cosmolocal.credit/contracts/routing) لمعرفة كيف تحسب البرمجيات عروض أسعار المسارات وتنفذها.

تتيح البرمجيات التبادل؛ وتبقى الجهات المصدرة مسؤولة عن وعود قسائمها، ويبقى مشرفو الصناديق مسؤولين عن قواعدهم المنشورة. ويخضع استخدام التطبيق العام إلى [شروط الخدمة](/ar/governance/terms).
