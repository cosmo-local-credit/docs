# प्रोटोकॉल

प्रतिबद्धता पूलिंग पहले से **चालू [CLC App](https://cosmolocal.credit)** में उपलब्ध है, जिसका निर्माण और संचालन [Grassroots Economics Foundation](https://grassecon.org) करता है। यह पृष्ठ उस काम कर रही सेवा के प्रोटोकॉल को समझाता है।

**Commitment Pooling Protocol (CPP)** बताता है कि स्वतंत्र रूप से संचालित पूल वाउचर कैसे चुनते हैं, विनिमय के नियम कैसे प्रकाशित करते हैं और विनिमय कैसे संभव बनाते हैं। धारक बाद में जारीकर्ता के पास वाउचर का उपयोग करके वादा की गई वस्तुएँ या सेवाएँ लेता है। ये अलग चरण हैं और इनकी ज़िम्मेदारियाँ भी अलग हैं।

यह साइट इन अवधारणाओं और CLC App के उपयोग को समझाती है। सॉफ़्टवेयर की कार्यप्रणाली, अनुबंधों, API, तैनाती और संचालन के लिए [CLC सॉफ़्टवेयर दस्तावेज़](https://software.cosmolocal.credit/) निर्णायक संदर्भ हैं। वे अभी अंग्रेज़ी में उपलब्ध हैं।

साझी शब्दावली के लिए [अवधारणाएँ और शब्दावली](/hi/introduction/concepts) से शुरू करें। [श्वेत पत्र](/hi/white-paper) मौजूदा सेवा के साथ भविष्य के विकास के अलग से चिन्हित प्रस्ताव भी बताता है।

मौजूदा खाते तक पहुँच, प्रोफ़ाइल दृश्यता, सूचीकरण की अनुमतियों और संदेशों के लिए [प्रमाणीकरण](https://software.cosmolocal.credit/core-api/authentication), [संसाधन और दृश्यता](https://software.cosmolocal.credit/core-api/resources-and-visibility) और [संदेश](https://software.cosmolocal.credit/core-api/messaging) के सॉफ़्टवेयर निर्देश देखें। मौजूदा क्रेडिट सीमाएँ अदला-बदली से अंदर आने वाली मात्रा रोकती हैं; सामान्य योगदान शेष को सीमा से ऊपर पहुँचा सकता है। [पूल संदर्भ](https://software.cosmolocal.credit/contracts/pools#credit-limits-and-direct-contributions) यह अंतर समझाता है।

## तैनाती का तरीका

अलग समुदाय और संगठन अपने नियमों के तहत संगत सॉफ़्टवेयर चला सकते हैं। Grassroots Economics Foundation [सार्वजनिक CLC App](https://cosmolocal.credit) चलाता है। हर तैनाती को अपने संचालकों, अनुबंधों और जवाबदेह अधिकारियों की पहचान बतानी चाहिए।

अनुबंध के पते, तैनाती के निर्देश तथा मालिकों और अपग्रेड की शक्तियों की जाँच के लिए [तैनाती और सत्यापन](https://software.cosmolocal.credit/contracts/deployments) देखें। सहायक सेवाएँ चलाने के लिए [CLC Core API](https://software.cosmolocal.credit/core-api/) से शुरू करें।

## मुख्य हिस्से

इन विषयों के लिए सॉफ़्टवेयर संदर्भ देखें:

| विषय | निर्णायक सॉफ़्टवेयर दस्तावेज़ |
| --- | --- |
| वाउचर बनाना, आपूर्ति और समाप्ति | [वाउचर](https://software.cosmolocal.credit/contracts/vouchers) |
| पूल के नियम, जमा, निकासी और नियंत्रण | [पूल](https://software.cosmolocal.credit/contracts/pools) |
| विनिमय दर की गणना | [Quoter](https://software.cosmolocal.credit/contracts/quoters) |
| स्वैप का निष्पादन, शुल्क और लेनदेन रिकॉर्ड | [स्वैप का कोटेशन और निपटान](https://software.cosmolocal.credit/contracts/swaps) |
| कई पूलों से होकर विनिमय | [रूटिंग](https://software.cosmolocal.credit/contracts/routing) |
| खोज और सहायक अनुबंध | [रजिस्ट्रियाँ और सहायक साधन](https://software.cosmolocal.credit/contracts/registries) |
| API अनुरोध और जवाब | [OpenAPI संदर्भ](https://software.cosmolocal.credit/core-api/reference) |
| बैकएंड और रूटिंग की सेटिंग | [कॉन्फ़िगरेशन](https://software.cosmolocal.credit/core-api/configuration) |

## एप्लीकेशन-स्तरीय रूटेड एक्सचेंज

उपयुक्त मार्ग उपलब्ध होने पर ऐप प्रतिभागी को कई पूलों से होकर विनिमय करने में मदद कर सकता है। प्रतिभागी कोटेशन की समीक्षा करता है और विनिमय की अनुमति देता है। हर पूल के अपने नियम और जवाबदेह पक्ष बने रहते हैं।

प्रतिभागियों के लिए इसका अर्थ समझने के लिए [मार्ग और ज़िम्मेदारियाँ](/hi/protocol/network) देखें। सॉफ़्टवेयर मार्ग का कोटेशन और निष्पादन कैसे करता है, इसके लिए [रूटिंग की कार्यप्रणाली](https://software.cosmolocal.credit/contracts/routing) देखें।

सॉफ़्टवेयर विनिमय संभव बनाता है। जारीकर्ता अपने वाउचर के वादों के लिए और पूल प्रबंधक अपने प्रकाशित नियमों के लिए ज़िम्मेदार रहते हैं। सार्वजनिक ऐप का उपयोग [सेवा की शर्तों](/hi/governance/terms) के तहत होता है।
