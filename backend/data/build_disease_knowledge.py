"""
Builds the complete disease_knowledge.json with all 38 PlantVillage classes
in English, Marathi, and Hindi.
"""
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE = DATA_DIR / "disease_knowledge.json"

KNOWLEDGE_ENTRIES = [
    {
        "class_name": "Apple___Apple_scab",
        "crop": {"en": "Apple", "mr": "सफरचंद", "hi": "सेब"},
        "disease_name": {"en": "Apple Scab", "mr": "सफरचंद खरुज (स्कॅब)", "hi": "सेब का पपड़ी रोग (स्कैब)"},
        "symptoms": {
            "en": "Olive-green to black velvety spots on leaves and fruit, causing leaf yellowing and premature fruit drop.",
            "mr": "पानांवर आणि फळांवर ऑलिव्ह-हिरवे ते काळे मखमली डाग पडतात, पाने पिवळी पडून फळे अकाली गळतात.",
            "hi": "पत्तियों और फलों पर जैतून-हरे से काले मखमली धब्बे बनते हैं, जिससे पत्तियां पीली होकर फल समय से पहले गिर जाते हैं।"
        },
        "causes": {
            "en": "Fungal infection caused by Venturia inaequalis, thriving in cool, wet spring weather.",
            "mr": "व्हेंशुरिया इनइक्वलिस या बुरशीमुळे होणारा संसर्ग; थंड आणि दमट हवेत वेगाने पसरतो.",
            "hi": "वेंटुरिया इनेक्वलिस कवक के कारण होता है, जो वसंत ऋतु में ठंडे और आर्द्र मौसम में फैलता है।"
        },
        "prevention": {
            "en": [
                "Plant scab-resistant apple cultivars.",
                "Rake and dispose of fallen infected leaves before winter.",
                "Prune trees annually to ensure good sunlight penetration and air circulation.",
                "Avoid overhead irrigation to keep foliage dry."
            ],
            "mr": [
                "खरुज रोगास प्रतिकारक सफरचंदाच्या जाती निवडा.",
                "झाडाखाली पडलेली रोगट पाने गोळा करून नष्ट करा.",
                "बागेत हवा आणि सूर्यप्रकाश खेळता राहण्यासाठी झाडांची योग्य छाटणी करा.",
                "पानांवर जास्त काळ पाणी साचणार नाही अशा ठिबक सिंचनाचा वापर करा."
            ],
            "hi": [
                "स्कैब-प्रतिरोधी सेब की किस्मों का चयन करें।",
                "पेड़ों के नीचे गिरी हुई संक्रमित पत्तियों को नष्ट कर दें।",
                "हवा और धूप के लिए पेड़ों की उचित छंटाई करें।",
                "पत्तियों को गीला होने से बचाने के लिए टपक सिंचाई अपनाएं।"
            ]
        },
        "management": {
            "en": [
                "Apply recommended protective bio-fungicides or copper sprays at green tip stage.",
                "Remove and burn badly blighted twigs and fruits.",
                "Consult your local Krishi Vigyan Kendra (KVK) or Agriculture Extension Officer for approved organic/chemical sprays."
            ],
            "mr": [
                "हिरव्या कोंब अवस्थेत जैविक किंवा तांबेयुक्त बुरशीनाशकाची योग्य फवारणी करा.",
                "तीव्र बाधित फांद्या व फळे कापून नष्ट करा.",
                "कोणत्याही रासायनिक फवारणीपूर्वी स्थानिक कृषी विज्ञान केंद्र (KVK) किंवा कृषी अधिकाऱ्यांचा सल्ला घ्या."
            ],
            "hi": [
                "शुरुआती अवस्था में कॉपर-युक्त अथवा जैविक कवकनाशी का छिड़काव करें।",
                "संक्रमित टहनियों और फलों को हटाकर नष्ट करें।",
                "रासायनिक उपचार से पूर्व स्थानीय कृषि विज्ञान केंद्र (KVK) अथवा कृषि अधिकारी से सलाह लें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Apple___Black_rot",
        "crop": {"en": "Apple", "mr": "सफरचंद", "hi": "सेब"},
        "disease_name": {"en": "Black Rot", "mr": "काळा सड रोग (ब्लॅक रॉट)", "hi": "काला सड़न रोग (ब्लैक रॉट)"},
        "symptoms": {
            "en": "Frogeye leaf spots with purple margins and mummified black rotting fruit clinging to branches.",
            "mr": "पानांवर जांभळ्या कडा असलेले गोल बेडूक-डोळ्यासारखे डाग आणि फळे काळी पडून सुकणे.",
            "hi": "पत्तियों पर बैंगनी किनारों वाले गोल मेंढक-आंख जैसे धब्बे और फलों का काला पड़कर सड़ना।"
        },
        "causes": {
            "en": "Botryosphaeria obtusa fungus infecting wounds, dead wood, and weakened fruit.",
            "mr": "बोट्रिओस्फेरिया ओब्टुसा बुरशीमुळे जखमांमधून आणि मृत लाकडामधून संसर्ग होतो.",
            "hi": "बोट्रियोस्फेरिया ऑबटुसा कवक के कारण संक्रमण होता है जो घावों के रास्ते फैलता है।"
        },
        "prevention": {
            "en": [
                "Prune dead or diseased branches during dry dormant season.",
                "Remove mummified fruit hanging from the canopy.",
                "Control wood-boring insects that create bark wounds."
            ],
            "mr": [
                "कोरड्या ऋतूत सुकलेल्या आणि रोगट फांद्यांची छाटणी करा.",
                "झाडावर अडकलेली काळी सुकलेली फळे काढून टाका.",
                "झाडाच्या सालीला जखमा करणाऱ्या किडींचा बंदोबस्त करा."
            ],
            "hi": [
                "सुखी और रोगग्रस्त शाखाओं को काटें।",
                "पेड़ों पर लटके सड़े हुए फलों को हटा दें।",
                "कीटों से छाल को होने वाले नुकसान से बचाएं।"
            ]
        },
        "management": {
            "en": [
                "Maintain orchard sanitation and prune cankers below the infected margins.",
                "Consult local agriculture extension officer before spraying fungicides."
            ],
            "mr": [
                "बागेत स्वच्छता ठेवा आणि जखमा झालेल्या भागाची स्वच्छता करा.",
                "फवारणीपूर्वी कृषी अधिकारी किंवा कृषी केंद्राचा सल्ला घ्या."
            ],
            "hi": [
                "बगीचे में स्वच्छता बनाए रखें और घावों को साफ करें।",
                "कवकनाशी छिड़काव से पहले कृषि वैज्ञानिक से मार्गदर्शन लें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Apple___Cedar_apple_rust",
        "crop": {"en": "Apple", "mr": "सफरचंद", "hi": "सेब"},
        "disease_name": {"en": "Cedar Apple Rust", "mr": "सिडार सफरचंद तांबेरा", "hi": "देवदार सेब गेरुई (रस्ट)"},
        "symptoms": {
            "en": "Bright orange-yellow spots on upper leaf surfaces and raised tube-like fungal structures beneath.",
            "mr": "पानांच्या वरच्या भागावर चमकदार नारंगी-पिवळे डाग आणि पाठीमागे बारीक नळीसारख्या बुरशीच्या रचना.",
            "hi": "पत्तियों की ऊपरी सतह पर चमकीले नारंगी-पीले धब्बे और नीचे की ओर उभरी हुई संरचनाएं।"
        },
        "causes": {
            "en": "Gymnosporangium juniperi-virginianae fungus requiring both cedar/juniper and apple hosts to complete lifecycle.",
            "mr": "जिम्नोस्पोरेंजियम बुरशी; जीवनचक्र पूर्ण करण्यासाठी सिडार आणि सफरचंद दोन्ही झाडांची गरज असते.",
            "hi": "जिम्नोस्पोरेंजियम कवक द्वारा, जिसके जीवन चक्र के लिए जुनिपर और सेब दोनों जरूरी होते हैं।"
        },
        "prevention": {
            "en": [
                "Remove nearby wild red cedar or juniper trees within 1-2 miles if feasible.",
                "Plant rust-resistant apple varieties.",
                "Inspect junipers for gall formation in early spring."
            ],
            "mr": [
                "शक्य असल्यास बागेजवळील रानटी सिडार झाडे काढून टाका.",
                "तांबेरा प्रतिकारक सफरचंदाच्या वाणांची लागवड करा.",
                "वसंत ऋतूत सिडार झाडांवरील गाठी तपासा."
            ],
            "hi": [
                "यदि संभव हो तो आसपास के जंगली जुनिपर के पौधे हटा दें।",
                "रस्ट-रोधी सेब की किस्में उगाएं।",
                "संक्रमित गांठों की निगरानी करें।"
            ]
        },
        "management": {
            "en": [
                "Apply sulfur-based or protective organic fungicides before blossom buds open.",
                "Consult local agriculture extension officer for area-specific spray calendar."
            ],
            "mr": [
                "फुलोरा सुरू होण्यापूर्वी गंधकयुक्त अथवा जैविक बुरशीनाशकाची फवारणी करा.",
                "स्थानिक कृषी केंद्राच्या सल्ल्याने फवारणी वेळापत्रक पाळा."
            ],
            "hi": [
                "फूल खिलने से पहले गंधक या अनुशंसित कवकनाशी का छिड़काव करें।",
                "उपचार हेतु स्थानीय कृषि विज्ञान केंद्र से संपर्क करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Apple___healthy",
        "crop": {"en": "Apple", "mr": "सफरचंद", "hi": "सेब"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Leaves are vibrant green, free of spots, blemishes, or necrosis.",
            "mr": "पाने हिरवीगार, डागरहित आणि निरोगी आहेत.",
            "hi": "पत्तियां पूरी तरह हरी, चमकदार और धब्बों से मुक्त हैं।"
        },
        "causes": {
            "en": "Optimal crop health with balanced soil nutrients and good orchard hygiene.",
            "mr": "योग्य खत व्यवस्थापन, हवा आणि पाण्याचे संतुलन.",
            "hi": "संतुलित पोषण, उचित सिंचाई और अच्छी देखभाल।"
        },
        "prevention": {
            "en": [
                "Maintain balanced N-P-K nutrition according to annual soil tests.",
                "Continue seasonal monitoring for pests and mildew.",
                "Ensure proper weed management around tree basins."
            ],
            "mr": [
                "माती परीक्षणानुसार समतोल खते द्या.",
                "कीड व बुरशीच्या लक्षणांवर नियमित लक्ष ठेवा.",
                "झाडांच्या बुंध्याभोवती तण व्यवस्थापन योग्य ठेवा."
            ],
            "hi": [
                "मिट्टी परीक्षण के अनुसार संतुलित खाद दें।",
                "नियमित रूप से कीटों और रोगों की निगरानी करें।",
                "पेड़ों के चारों ओर खरपतवार नियंत्रण बनाए रखें।"
            ]
        },
        "management": {
            "en": [
                "No disease treatment needed. Continue good agricultural practices.",
                "Contact local extension staff for seasonal nutrient management advice."
            ],
            "mr": [
                "कोणत्याही उपचाराची गरज नाही. नियमित देखभाल चालू ठेवा.",
                "पोषक घटकांसाठी स्थानिक कृषी तज्ज्ञांचा सल्ला घ्या."
            ],
            "hi": [
                "किसी उपचार की आवश्यकता नहीं है। सामान्य कृषि विधियां जारी रखें।",
                "पोषक तत्वों के लिए कृषि विस्तार अधिकारी से परामर्श ले सकते हैं।"
            ]
        },
        "is_healthy": True
    },
    {
        "class_name": "Blueberry___healthy",
        "crop": {"en": "Blueberry", "mr": "ब्लूबेरी", "hi": "ब्लूबेरी"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Uniform green foliage, firm stems, absence of chlorosis or leaf curling.",
            "mr": "पाने एकसारखी हिरवी, सशक्त खोड आणि पानांवर पिवळेपणा नाही.",
            "hi": "पत्तियां एक समान हरी और स्वस्थ हैं, कोई रोग लक्षण नहीं है।"
        },
        "causes": {
            "en": "Appropriate acidic soil pH (4.5 - 5.5) and good drainage.",
            "mr": "योग्य आम्लयुक्त जमिनीचा सामू (pH 4.5-5.5) आणि चांगला निचरा.",
            "hi": "उपयुक्त अम्लीय मृदा (pH 4.5-5.5) और उचित जल निकासी।"
        },
        "prevention": {
            "en": [
                "Maintain soil acidity with pine bark or elemental sulfur as needed.",
                "Use pine needle mulch to conserve moisture and suppress weeds.",
                "Ensure drip irrigation to prevent root rot."
            ],
            "mr": [
                "मातीचा आम्ल निर्देशांक योग्य राखण्यासाठी योग्य घटकांचा वापर करा.",
                "ओलावा टिकवण्यासाठी आच्छादनाचा (मल्चिंग) वापर करा.",
                "मुळांना कुजण्यापासून वाचवण्यासाठी ठिबक सिंचनाचा वापर करा."
            ],
            "hi": [
                "मिट्टी का पीएच अम्लीय बनाए रखें।",
                "नमी संरक्षण के लिए मल्चिंग करें।",
                "उचित सिंचाई प्रणाली अपनाएं।"
            ]
        },
        "management": {
            "en": [
                "No curative intervention required.",
                "Maintain standard crop fertigation protocol."
            ],
            "mr": [
                "कोणत्याही फवारणीची गरज नाही. नियमित पाणी व खते द्या.",
                "स्थानिक बागायती तज्ज्ञांचे मार्गदर्शन घेत राहा."
            ],
            "hi": [
                "किसी इलाज की जरूरत नहीं है। उचित पोषण जारी रखें।",
                "नियमित कृषि परामर्श का पालन करें।"
            ]
        },
        "is_healthy": True
    },
    {
        "class_name": "Cherry_(including_sour)___Powdery_mildew",
        "crop": {"en": "Cherry", "mr": "चेरी", "hi": "चेरी"},
        "disease_name": {"en": "Powdery Mildew", "mr": "भुरी रोग (पावडरी मिल्ड्यू)", "hi": "चूर्णिल आसिता (पाउडरी मिल्ड्यू)"},
        "symptoms": {
            "en": "White powdery fungal coating on leaves and young shoots, resulting in leaf distortion and stunted terminal growth.",
            "mr": "पानांवर आणि कोवळ्या फांद्यांवर पांढऱ्या भुकटीसारखा बुरशीचा थर, पाने आकसणे.",
            "hi": "पत्तियों और नई टहनियों पर सफेद पाउडर जैसी परत जम जाना, पत्तियों का मुड़ना।"
        },
        "causes": {
            "en": "Podosphaera clandestina fungus, favored by warm, humid, low-light conditions.",
            "mr": "पोडोस्फेरा बुरशी; उबदार, दमट आणि कमी सूर्यप्रकाशाच्या वातावरणात झपाट्याने वाढते.",
            "hi": "पोडोस्फेरा कवक द्वारा, जो गर्म और उमस भरे वातावरण में पनपता है।"
        },
        "prevention": {
            "en": [
                "Prune canopies to improve air circulation and sunlight penetration.",
                "Avoid over-fertilization with excess nitrogen which promotes susceptible lush foliage.",
                "Apply preventive organic neem oil or potassium bicarbonate early."
            ],
            "mr": [
                "झाडांमध्ये हवा खेळती राहण्यासाठी छाटणी करा.",
                "नत्राचा (युरिया) अतिवापर टाळा ज्यामुळे कोवळी रोगट पाने वाढतात.",
                "सुरुवातीला प्रतिबंधक म्हणून निंबोळी अर्क किंवा सेंद्रिय घटकांची फवारणी करा."
            ],
            "hi": [
                "हवा के संचार के लिए छंटाई करें।",
                "अत्यधिक नाइट्रोजन खाद के प्रयोग से बचें।",
                "शुरुआती चरण में नीम तेल या जैविक उपचार करें।"
            ]
        },
        "management": {
            "en": [
                "Prune and destroy infected terminal shoots.",
                "Apply wettable sulfur or approved bio-fungicides per local KVK guidelines."
            ],
            "mr": [
                "बाधित फांद्या छाटून नष्ट करा.",
                "कृषी विज्ञान केंद्राच्या सल्ल्याने विद्राव्य गंधक किंवा जैविक बुरशीनाशकाचा वापर करा."
            ],
            "hi": [
                "रोगग्रस्त टहनियों को काटकर नष्ट करें।",
                "कृषि विज्ञान केंद्र की सलाह पर घुलनशील गंधक का छिड़काव करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Cherry_(including_sour)___healthy",
        "crop": {"en": "Cherry", "mr": "चेरी", "hi": "चेरी"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Lush dark green leaves, smooth surface, healthy leaf margin without spots.",
            "mr": "गडद हिरवी पाने, गुळगुळीत पृष्ठभाग, डाग नसलेल्या निरोगी कडा.",
            "hi": "गहरी हरी, चिकनी और स्वस्थ पत्तियां, कोई रोग के लक्षण नहीं।"
        },
        "causes": {
            "en": "Optimal cultivation practices, good soil aeration, and balanced moisture.",
            "mr": "उत्कृष्ट मशागत, पाण्याचा चांगला निचरा आणि समतोल खते.",
            "hi": "उचित पोषण, सही सिंचाई और उपयुक्त वातावरण।"
        },
        "prevention": {
            "en": [
                "Maintain scheduled irrigation during fruit development.",
                "Monitor periodically for aphids and fruit flies."
            ],
            "mr": [
                "फळधारणेदरम्यान वेळेवर पाणी द्या.",
                "मावा व फळमाशीच्या प्रादुर्भावावर लक्ष ठेवा."
            ],
            "hi": [
                "फल विकास के समय नियमित सिंचाई करें।",
                "कीटों की नियमित निगरानी करें।"
            ]
        },
        "management": {
            "en": ["No action required. Keep up regular orchard care."],
            "mr": ["कोणत्याही उपचाराची गरज नाही. नियमित देखभाल ठेवा."],
            "hi": ["कोई उपचार आवश्यक नहीं है। सामान्य देखभाल जारी रखें।"]
        },
        "is_healthy": True
    },
    {
        "class_name": "Corn_(maize)___Cercospora_leaf_spot_Gray_leaf_spot",
        "crop": {"en": "Corn (Maize)", "mr": "मका", "hi": "मक्का"},
        "disease_name": {"en": "Gray Leaf Spot", "mr": "राखाडी पानांवरील ठिपके (ग्रे लीफ स्पॉट)", "hi": "भूरा पत्ती धब्बा (ग्रे लीफ स्पॉट)"},
        "symptoms": {
            "en": "Rectangular, brown to gray lesions running parallel to leaf veins, causing extensive blighting.",
            "mr": "पानांच्या शिरांना समांतर असणारे आयताकृती, राखाडी किंवा तपकिरी डाग, ज्यामुळे पाने सुकतात.",
            "hi": "पत्तियों की नसों के समानांतर आयताकार भूरे-धूसर धब्बे जो पत्तियों को झुलसा देते हैं।"
        },
        "causes": {
            "en": "Cercospora zeae-maydis fungus surviving in crop debris under warm, humid conditions.",
            "mr": "सार्कोस्पोरा झिया-मायडीस बुरशी; पिकांच्या अवशेषांमध्ये राहून उबदार दमट हवेत पसरते.",
            "hi": "सर्कोस्पोरा जिया-मायडिस कवक, जो पुरानी फसल के अवशेषों और नमी में तेजी से फैलता है।"
        },
        "prevention": {
            "en": [
                "Plant hybrid maize varieties with confirmed resistance to gray leaf spot.",
                "Rotate crops with non-grasses such as soybean or legumes.",
                "Incorporate crop residue into soil via deep plowing after harvest."
            ],
            "mr": [
                "ग्रे लीफ स्पॉट रोगास प्रतिकारक संकरित मका वाणांची निवड करा.",
                "सोयाबीन किंवा कडधान्य पिकांसोबत फेरपालट करा.",
                "कापणीनंतर पिकांचे अवशेष जमिनीत खोल नांगरून गाडा."
            ],
            "hi": [
                "प्रतिरोधी संकरित मक्का किस्मों की बुवाई करें।",
                "दलहनी फसलों जैसे सोयाबीन के साथ फसल चक्र अपनाएं।",
                "फसल अवशेषों को गहरी जुताई करके मिट्टी में दबा दें।"
            ]
        },
        "management": {
            "en": [
                "Scout fields at silking stage for lesion spread toward the ear leaf.",
                "Consult local agriculture officer for certified foliar fungicides if severe."
            ],
            "mr": [
                "कणीस भरण्याच्या काळात पानांवरील डागांची नियमित पाहणी करा.",
                "तीव्र प्रादुर्भाव असल्यास कृषी अधिकाऱ्यांच्या सल्ल्याने बुरशीनाशक फवारणी करा."
            ],
            "hi": [
                "भुट्टा बनने के समय पत्तियों पर धब्बों की निगरानी करें।",
                "गंभीर स्थिति में कृषि अधिकारी की सलाह पर कवकनाशी का प्रयोग करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Corn_(maize)___Common_rust_",
        "crop": {"en": "Corn (Maize)", "mr": "मका", "hi": "मक्का"},
        "disease_name": {"en": "Common Rust", "mr": "मक्यावरील तांबेरा", "hi": "मक्के की गेरुई (कॉमन रस्ट)"},
        "symptoms": {
            "en": "Cinnamon-brown powdery pustules scattered on both upper and lower leaf surfaces, rupturing epidermis.",
            "mr": "पानांच्या दोन्ही बाजूंवर दालचिनीसारख्या तपकिरी रंगाच्या बारीक फोडासारख्या बुरशीच्या पुटकुळ्या.",
            "hi": "पत्तियों की दोनों सतहों पर दालचीनी जैसे भूरे रंग के फफोले (पुस्ट्यूल्स), जो चूर्ण बिखेरते हैं।"
        },
        "causes": {
            "en": "Puccinia sorghi fungus, favored by cool temperatures (16-25°C) and high relative humidity.",
            "mr": "पुक्सिनिया सोर्घाय बुरशी; थंड हवामान (१६-२५°C) आणि जास्त आर्द्रतेमध्ये प्रादुर्भाव वाढतो.",
            "hi": "पक्सिनिया सोर्घाई कवक, जो ठंडे तापमान और उच्च आर्द्रता में पनपता है।"
        },
        "prevention": {
            "en": [
                "Select corn hybrids possessing specific (Rp) resistance genes.",
                "Plant early in the season to avoid peak spore migration period.",
                "Maintain optimal plant spacing for ventilation."
            ],
            "mr": [
                "तांबेरा प्रतिकारक मक्याचे संकरित बियाणे वापरा.",
                "हंगाम सुरू होताच वेळेवर पेरणी करा.",
                "रोपांमध्ये योग्य अंतर ठेवा जेणेकरून हवा खेळती राहील."
            ],
            "hi": [
                "रोग प्रतिरोधी संकरित बीजों का प्रयोग करें।",
                "मौसम की शुरुआत में समय पर बुवाई करें।",
                "पौधों के बीच उचित दूरी रखें।"
            ]
        },
        "management": {
            "en": [
                "Monitor upper leaves before tasseling; apply approved bio-agents or sprays if lesions escalate.",
                "Always check with local KVK before chemical intervention."
            ],
            "mr": [
                "तुरा येण्यापूर्वी पानांचे निरीक्षण करा; गरज भासल्यास जैविक किंवा शिफारशीत फवारणी करा.",
                "कोणत्याही फवारणीसाठी कृषी विज्ञान केंद्राचा सल्ला घ्या."
            ],
            "hi": [
                "मंजरी निकलने से पहले पत्तियों की जांच करें।",
                "रासायनिक उपचार से पहले कृषि विज्ञान केंद्र से संपर्क करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Corn_(maize)___Northern_Leaf_Blight",
        "crop": {"en": "Corn (Maize)", "mr": "मका", "hi": "मक्का"},
        "disease_name": {"en": "Northern Leaf Blight", "mr": "उत्तरी पानांचा करपा (नॉर्दर्न लीफ ब्लाइट)", "hi": "उत्तरी पत्ती झुलसा रोग"},
        "symptoms": {
            "en": "Long elliptical cigar-shaped grayish-green to tan lesions that coalesce across leaves.",
            "mr": "पानांवर सिगारच्या आकाराचे लांबट राखाडी-हिरवट ते तपकिरी डाग, ज्यामुळे संपूर्ण पान करपते.",
            "hi": "पत्तियों पर सिगार के आकार के लंबे, धूसर-हरे से भूरे धब्बे, जो पूरी पत्ती को सुखा देते हैं।"
        },
        "causes": {
            "en": "Exserohilum turcicum fungus thriving during prolonged wet weather and moderate warmth.",
            "mr": "एक्सेरोहिलम टर्सिकम बुरशी; दीर्घकाळ पाऊस आणि दमट हवेत वेगाने पसरते.",
            "hi": "एक्सरोहिलम टर्सिकम कवक के कारण, जो लंबे समय तक नम मौसम में तेजी से फैलता है।"
        },
        "prevention": {
            "en": [
                "Utilize resistant seed varieties (e.g., Ht gene hybrids).",
                "Follow a two-year crop rotation out of maize.",
                "Till crop residues into the soil to accelerate decomposition."
            ],
            "mr": [
                "करपा प्रतिकारक बियाणांची निवड करा.",
                "मका पिकाची फेरपालट इतर पिकांसोबत करा.",
                "कापणीनंतर जमिनीची खोल नांगरणी करून अवशेष कुजवा."
            ],
            "hi": [
                "रोग प्रतिरोधी संकरित बीजों का चयन करें।",
                "मक्के के साथ फसल चक्र अपनाएं।",
                "फसल कटाई के बाद गहरी जुताई करें।"
            ]
        },
        "management": {
            "en": [
                "Apply certified fungicide spray if lesions develop on ear leaves before pollination.",
                "Seek direct advice from Krishi Vigyan Kendra agronomists."
            ],
            "mr": [
                "परागीभवनापूर्वी कणसाजवळच्या पानांवर डाग दिसल्यास शिफारशीत बुरशीनाशक फवारा.",
                "कृषी विज्ञान केंद्रातील तज्ज्ञांचा प्रत्यक्ष सल्ला घ्या."
            ],
            "hi": [
                "परागण से पहले धब्बे दिखने पर अनुशंसित कवकनाशी का छिड़काव करें।",
                "कृषि विज्ञान केंद्र के विशेषज्ञों से परामर्श लें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Corn_(maize)___healthy",
        "crop": {"en": "Corn (Maize)", "mr": "मका", "hi": "मक्का"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Broad, vibrant green leaves with sturdy midribs and no spotting.",
            "mr": "पाने रुंद, टवटवीत हिरवी आणि डागमुक्त आहेत.",
            "hi": "पत्तियां चौड़ी, गहरी हरी और पूरी तरह रोगमुक्त हैं।"
        },
        "causes": {
            "en": "Proper soil nitrogen, balanced phosphorus, and healthy moisture regime.",
            "mr": "जमिनीत नत्र आणि स्फुरदचे योग्य प्रमाण व वेळेवर पाणी.",
            "hi": "संतुलित नाइट्रोजन, फास्फोरस और समय पर सिंचाई।"
        },
        "prevention": {
            "en": [
                "Maintain split application of nitrogen during vegetative growth.",
                "Keep fields weed-free during early growth stages."
            ],
            "mr": [
                "वाढीच्या काळात युरिया खताची विभागून मात्रा द्या.",
                "सुरुवातीच्या काळात शेत तणमुक्त ठेवा."
            ],
            "hi": [
                "वानस्पतिक वृद्धि के समय नाइट्रोजन की संतुलित खुराक दें।",
                "खेत को खरपतवार मुक्त रखें।"
            ]
        },
        "management": {
            "en": ["No disease control needed. Ensure adequate irrigation during flowering."],
            "mr": ["कोणत्याही उपचाराची गरज नाही. फुलोरा काळात पाणी कमी पडू देऊ नका."],
            "hi": ["कोई उपचार आवश्यक नहीं है। फूल आते समय सिंचाई का ध्यान रखें।"]
        },
        "is_healthy": True
    },
    {
        "class_name": "Grape___Black_rot",
        "crop": {"en": "Grape", "mr": "द्राक्षे", "hi": "अंगूर"},
        "disease_name": {"en": "Black Rot", "mr": "काळा कुजवा (ब्लॅक रॉट)", "hi": "काला सड़न रोग (ब्लैक रॉट)"},
        "symptoms": {
            "en": "Reddish-brown circular spots with black dots on leaves; berries shrivel into hard, black mummies.",
            "mr": "पानांवर लालसर तपकिरी डाग आणि द्राक्षाचे मणी काळे पडून सुकणे.",
            "hi": "पत्तियों पर लाल-भूरे गोल धब्बे और अंगूर के दाने सूखकर काले और कड़े हो जाना।"
        },
        "causes": {
            "en": "Guignardia bidwellii fungus, overwintering in cane lesions and dried mummified berries.",
            "mr": "गिग्नार्डिया बिडवेली बुरशी; सुकलेल्या मण्यांमध्ये आणि वेलीच्या सालीत टिकून राहते.",
            "hi": "गुइग्नार्डिया बिडवेली कवक, जो सूखे दानों और बेल की छाल में जीवित रहता है।"
        },
        "prevention": {
            "en": [
                "Collect and burn all mummified grapes during winter pruning.",
                "Prune canopies to improve air flow and sun exposure around grape clusters.",
                "Cultivate soil under vines to bury overwintering spores."
            ],
            "mr": [
                "छाटणीच्या वेळी सर्व सुकलेले रोगट मणी वेचून जाळून टाका.",
                "घडांभोवती हवा आणि ऊन पोहोचण्यासाठी योग्य कॅनोपी व्यवस्थापन करा.",
                "वेलींच्या बुंध्याभोवती मशागत करून बुरशीचे अंश नष्ट करा."
            ],
            "hi": [
                "छंटाई के दौरान सभी सूखे काले अंगूरों को इकट्ठा करके जला दें।",
                "गुच्छों तक हवा और धूप पहुंचने के लिए पत्तियों की छंटाई करें।",
                "बेलों के नीचे मिट्टी की जुताई करें।"
            ]
        },
        "management": {
            "en": [
                "Begin preventive organic/copper fungicide applications from bud break through 4 weeks post-bloom.",
                "Consult National Research Centre for Grapes (NRCG) or local KVK before chemical treatment."
            ],
            "mr": [
                "कोंब फुटल्यापासून फुलोऱ्यापर्यंत योग्य प्रतिबंधक फवारण्या घ्या.",
                "कोणत्याही रासायनिक उपायासाठी राष्ट्रीय द्राक्ष संशोधन केंद्र (NRCG) किंवा कृषी अधिकाऱ्यांचा सल्ला घ्या."
            ],
            "hi": [
                "कलियां खिलने से लेकर फूल आने के बाद तक सुरक्षात्मक छिड़काव करें।",
                "राष्ट्रीय अंगूर अनुसंधान केंद्र या स्थानीय कृषि वैज्ञानिक से सलाह लें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Grape___Esca_(Black_Measles)",
        "crop": {"en": "Grape", "mr": "द्राक्षे", "hi": "अंगूर"},
        "disease_name": {"en": "Esca (Black Measles)", "mr": "एस्का (काळी देवी / टायगर स्ट्राइप)", "hi": "एस्का (ब्लैक मीजल्स)"},
        "symptoms": {
            "en": "Tiger-stripe patterns of yellow and brown interveinal necrosis on leaves; dark spots on berries.",
            "mr": "पानांवर वाघाच्या पट्ट्यांसारखे पिवळे-तपकिरी चट्टे (टायगर स्ट्राइप) आणि मण्यांवर बारीक काळे ठिपके.",
            "hi": "पत्तियों की नसों के बीच बाघ जैसी धारियों वाले धब्बे और दानों पर काले चकत्ते।"
        },
        "causes": {
            "en": "Fungal trunk pathogen complex (Phaeomoniella chlamydospora and Phaeoacremonium) entering through pruning wounds.",
            "mr": "वेलीच्या खोडावर आक्रमण करणाऱ्या बुरशींचा संसर्ग; छाटणीच्या जखमांतून शरीरात शिरतात.",
            "hi": "कवक समूह जो छंटाई के दौरान बने घावों के रास्ते तने में प्रवेश करता है।"
        },
        "prevention": {
            "en": [
                "Prune vines in dry weather and protect fresh cut surfaces with wound sealant.",
                "Avoid large trunk cuts during wet winter periods.",
                "Disinfect pruning shears regularly with alcohol or bleach solution."
            ],
            "mr": [
                "छाटणी नेहमी कोरड्या हवेत करा आणि मोठ्या जखमांवर बोर्डो पेस्ट लावा.",
                "ओल्या हवेत छाटणी करणे टाळा.",
                "छाटणीची कात्री किंवा कटर वेळोवेळी निर्जंतुक करा."
            ],
            "hi": [
                "सूखे मौसम में छंटाई करें और घाव पर बोर्डो पेस्ट लगाएं।",
                "गीले मौसम में बड़े कट लगाने से बचें।",
                "छंटाई के औजारों को नियमित रूप से सैनिटाइज करें।"
            ]
        },
        "management": {
            "en": [
                "Mark symptomatic vines and prune below cankers back to healthy white wood.",
                "Consult your viticulture extension specialist or local agriculture office."
            ],
            "mr": [
                "रोगट वेलींवर खूण करा आणि बाधित भाग कापून निरोगी पांढरे लाकूड येईपर्यंत छाटा.",
                "द्राक्ष तज्ज्ञ किंवा स्थानिक कृषी कार्यालयाशी संपर्क साधा."
            ],
            "hi": [
                "लक्षण वाली बेलों को चिह्नित करें और संक्रमित हिस्से को काटकर अलग करें।",
                "अंगूर विशेषज्ञ या स्थानीय कृषि अधिकारी से मार्गदर्शन लें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)",
        "crop": {"en": "Grape", "mr": "द्राक्षे", "hi": "अंगूर"},
        "disease_name": {"en": "Leaf Blight", "mr": "पानांवरील करपा (इसारिओप्सिस लीफ स्पॉट)", "hi": "पत्ती झुलसा (इसारिओप्सिस लीफ स्पॉट)"},
        "symptoms": {
            "en": "Irregular dark brown patches on leaves with dark borders, turning dry and dropping early.",
            "mr": "पानांवर अनियमित गडद तपकिरी रंगाचे डाग, पाने सुकणे आणि अकाली गळणे.",
            "hi": "पत्तियों पर अनियमित गहरे भूरे धब्बे, पत्तियां सूखकर समय से पहले गिरना।"
        },
        "causes": {
            "en": "Pseudocercospora cladosporioides (Isariopsis clavispora) fungus in warm, wet canopy conditions.",
            "mr": "स्यूडोसरकोस्पोरा बुरशी; उबदार व दमट हवेत प्रादुर्भाव वाढतो.",
            "hi": "स्यूडोसरकोस्पोरा कवक, जो उमस भरे और नम मौसम में तेजी से फैलता है।"
        },
        "prevention": {
            "en": [
                "Thin shoots and remove lower foliage to enhance air movement.",
                "Manage weeds under vine rows to reduce humidity.",
                "Ensure balanced potash application to strengthen leaf cuticle."
            ],
            "mr": [
                "वेलीतील गर्दी कमी करा आणि खालील पाने काढून हवा खेळती ठेवा.",
                "आर्द्रता कमी करण्यासाठी वेलींखालील तण काढून टाका.",
                "पानांची प्रतिकारशक्ती वाढवण्यासाठी पालाशची (Potash) योग्य मात्रा द्या."
            ],
            "hi": [
                "हवा के संचार के लिए अनावश्यक पत्तियों को हटाएं।",
                "बेलों के नीचे खरपतवार हटाकर नमी नियंत्रित करें।",
                "पोटाश की उचित मात्रा देकर पत्तियों को मजबूत बनाएं।"
            ]
        },
        "management": {
            "en": [
                "Apply approved protective copper oxychloride or bio-fungicides after rains.",
                "Seek guidance from NRCG or state agriculture department."
            ],
            "mr": [
                "पावसानंतर कॉपर ऑक्सिक्लोराईड किंवा जैविक बुरशीनाशकाची फवारणी करा.",
                "स्थानिक कृषी विभाग किंवा संशोधन केंद्राचा सल्ला घ्या."
            ],
            "hi": [
                "बारिश के बाद कॉपर ऑक्सीक्लोराइड या जैविक कवकनाशी का छिड़काव करें।",
                "कृषि विज्ञान केंद्र के विशेषज्ञों से संपर्क करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Grape___healthy",
        "crop": {"en": "Grape", "mr": "द्राक्षे", "hi": "अंगूर"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Broad, green leaves with distinct lobes, healthy veins, and clean leaf surfaces.",
            "mr": "पाने रुंद, चमकदार हिरवी आणि सर्व शिरा डागमुक्त व निरोगी आहेत.",
            "hi": "पत्तियां चौड़ी, स्वस्थ हरी और बिना किसी दाग-धब्बे के हैं।"
        },
        "causes": {
            "en": "Balanced nutrition, scientific drip fertigation, and proactive canopy training.",
            "mr": "समतोल पोषण, योग्य ठिबक सिंचन आणि उत्कृष्ट वेलीचे व्यवस्थापन.",
            "hi": "संतुलित पोषण, टपक सिंचाई और उचित रख-रखाव।"
        },
        "prevention": {
            "en": [
                "Continue standard preventive canopy sprays.",
                "Maintain scheduled vine nutrition based on petiole analysis."
            ],
            "mr": [
                "नियमित प्रतिबंधक व्यवस्थापन चालू ठेवा.",
                "पान-देठ (पिटिओल) तपासणीनुसार विहित खते द्या."
            ],
            "hi": [
                "नियमित सुरक्षात्मक देखभाल जारी रखें।",
                "पत्ती परीक्षण के आधार पर खाद और पानी दें।"
            ]
        },
        "management": {
            "en": ["No disease treatment needed. Continue good vineyard practices."],
            "mr": ["कोणत्याही उपचाराची गरज नाही. उत्तम बागायती पद्धती चालू ठेवा."],
            "hi": ["कोई उपचार आवश्यक नहीं है। सामान्य देखभाल जारी रखें।"]
        },
        "is_healthy": True
    },
    {
        "class_name": "Orange___Haunglongbing_(Citrus_greening)",
        "crop": {"en": "Orange", "mr": "संत्री", "hi": "संतरा"},
        "disease_name": {"en": "Citrus Greening (Huanglongbing)", "mr": "संत्र्यावरील सायट्रस ग्रीनिंग (सिट्रस डायबॅक)", "hi": "सिट्रस ग्रीनिंग (सिट्रस डाईबैक)"},
        "symptoms": {
            "en": "Asymmetric blotchy mottling on leaves, yellow shoots, small lopsided bitter fruit that remains green.",
            "mr": "पानांवर असमान पिवळे-हिरवे चट्टे (ब्लॉची मॉटल), फळे वाकडीतिकडी लहान राहणे व हिरवीच राहणे.",
            "hi": "पत्तियों पर असमान पीले-हरे धब्बे, टहनियों का पीला पड़ना, फल छोटे, कड़वे और नीचे से हरे रहना।"
        },
        "causes": {
            "en": "Candidatus Liberibacter asiaticus bacterium transmitted by the Asian citrus psyllid insect vector.",
            "mr": "कँडिडेटस लिब्रीबॅक्टर जिवाणू; सिट्रस सायला या रसशोषक किडीमुळे एका झाडावरून दुसऱ्या झाडावर पसरतो.",
            "hi": "कैंडिडेटस लिब्रीबैक्टर जीवाणु, जो एशियन सिट्रस साइला कीट द्वारा फैलता है।"
        },
        "prevention": {
            "en": [
                "Plant certified disease-free saplings from accredited nurseries.",
                "Monitor and control Asian citrus psyllid vector populations diligently.",
                "Eradicate and burn severely infected trees to protect surrounding orchards."
            ],
            "mr": [
                "फक्त प्रमाणित आणि रोगमुक्त रोपवाटिकेतून कलमे आणा.",
                "सिट्रस सायला किडीचे नियमित निरीक्षण आणि नियंत्रण करा.",
                "बागेतील तीव्र बाधित झाडे मुळासकट उपटून नष्ट करा जेणेकरून इतर झाडे वाचतील."
            ],
            "hi": [
                "प्रमाणित नर्सरी से रोगमुक्त पौधे ही खरीदें।",
                "साइला कीट की नियमित निगरानी और नियंत्रण करें।",
                "संक्रमित पेड़ों को उखाड़कर नष्ट कर दें ताकि अन्य पेड़ सुरक्षित रहें।"
            ]
        },
        "management": {
            "en": [
                "There is no cure once infected; supply micronutrients (Zinc, Iron, Manganese) to prolong tree vigor.",
                "Contact State Horticulture Department or Central Citrus Research Institute (CCRI) immediately."
            ],
            "mr": [
                "या रोगावर खात्रीशीर औषध नाही; झाडाचे आयुष्य वाढवण्यासाठी जस्त, लोह, मंगल ही सूक्ष्मद्रव्ये द्या.",
                "केंद्रीय लिंबूवर्गीय फळ संशोधन संस्था (CCRI) किंवा स्थानिक कृषी अधिकाऱ्यांशी तातडीने संपर्क साधा."
            ],
            "hi": [
                "संक्रमण के बाद इसका कोई सीधा इलाज नहीं है; पेड़ की ताकत बढ़ाने के लिए सूक्ष्म पोषक तत्व दें।",
                "केंद्रीय नींबू वर्गीय फल अनुसंधान संस्थान या कृषि अधिकारी से तुरंत संपर्क करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Peach___Bacterial_spot",
        "crop": {"en": "Peach", "mr": "पीच (सफेतू)", "hi": "आड़ू (पीच)"},
        "disease_name": {"en": "Bacterial Spot", "mr": "जिवाणूजन्य ठिपके (बॅक्टेरियल स्पॉट)", "hi": "जीवाणु धब्बा रोग (बैक्टीरियल स्पॉट)"},
        "symptoms": {
            "en": "Water-soaked polygonal leaf lesions turning dark and dropping out (shot-hole effect); cracked fruit pitted with gum.",
            "mr": "पानांवर पाण्यासारखे तेलकट डाग जे सुकल्यावर गळून पाडतात (शॉट-होल) आणि फळांवर भेगा पडून डिंक वाहणे.",
            "hi": "पत्तियों पर कोणीय धब्बे जो सूखकर गिर जाते हैं और छेद बन जाते हैं; फलों पर दरारें पड़ना।"
        },
        "causes": {
            "en": "Xanthomonas arboricola pv. pruni bacterium spread by wind-driven rain and sandy soils.",
            "mr": "झँथोमोनास जिवाणू; सोसाट्याचा वारा आणि पावसाच्या थेंबांद्वारे वेगाने पसरतो.",
            "hi": "जैंथोमोनास जीवाणु, जो हवा और बारिश की बूंदों के माध्यम से फैलता है।"
        },
        "prevention": {
            "en": [
                "Select resistant cultivars suited to local climate.",
                "Establish windbreaks to minimize wind-blown sand abrasion on leaves.",
                "Avoid high nitrogen applications that stimulate late susceptible growth."
            ],
            "mr": [
                "रोगास प्रतिकारक जातींची लागवड करा.",
                "वाऱ्यामुळे पानांना होणाऱ्या जखमा टाळण्यासाठी कुंपणावर वारा संरक्षक झाडे लावा.",
                "अतिरिक्त नत्र खत देणे टाळा."
            ],
            "hi": [
                "प्रतिरोधी किस्में लगाएं।",
                "हवा से बचाव के लिए वायुरोधी पेड़ लगाएं।",
                "अत्यधिक नाइट्रोजन खाद से बचें।"
            ]
        },
        "management": {
            "en": [
                "Apply dormant copper sprays before bud swell under agricultural guidance.",
                "Consult local horticulture extension officer for bactericide advice."
            ],
            "mr": [
                "कोंब फुटण्यापूर्वी कॉपरयुक्त प्रतिबंधक फवारणी कृषी सल्ल्याने करा.",
                "जिवाणूनाशकांच्या योग्य वापरासाठी स्थानिक कृषी तज्ज्ञांचा सल्ला घ्या."
            ],
            "hi": [
                "कलियां निकलने से पहले कॉपर का सुरक्षात्मक छिड़काव करें।",
                "जीवाणुनाशक के प्रयोग के लिए कृषि विशेषज्ञ से परामर्श लें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Peach___healthy",
        "crop": {"en": "Peach", "mr": "पीच (सफेतू)", "hi": "आड़ू (पीच)"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Elongated lanceolate leaves, bright green, smooth edges without perforations.",
            "mr": "पाने लांबट, टवटवीत हिरवी, कडा गुळगुळीत आणि छिद्र नसलेली.",
            "hi": "पत्तियां चमकदार हरी, चिकनी और छिद्र रहित हैं।"
        },
        "causes": {
            "en": "Well-drained sandy loam soil, proper winter chilling, and balanced nutrients.",
            "mr": "उत्कृष्ट पाण्याचा निचरा आणि संतुलित अन्नद्रव्ये.",
            "hi": "अच्छी जल निकासी वाली मिट्टी और संतुलित पोषण।"
        },
        "prevention": {
            "en": [
                "Maintain uniform tree basin moisture.",
                "Follow regular pruning schedule to balance fruiting wood."
            ],
            "mr": [
                "बुंध्याभोवती पाण्याचा समतोल ओलावा ठेवा.",
                "योग्य फळधारणेसाठी नियमित छाटणी करा."
            ],
            "hi": [
                "पेड़ की जड़ों में उचित नमी बनाए रखें।",
                "नियमित छंटाई का ध्यान रखें।"
            ]
        },
        "management": {
            "en": ["No intervention required. Keep standard orchard care."],
            "mr": ["कोणत्याही उपचाराची गरज नाही. नियमित निगा राखा."],
            "hi": ["कोई उपचार आवश्यक नहीं है। सामान्य देखभाल जारी रखें।"]
        },
        "is_healthy": True
    },
    {
        "class_name": "Pepper,_bell___Bacterial_spot",
        "crop": {"en": "Bell Pepper (Capsicum)", "mr": "ढोबळी मिरची (शिमला मिरची)", "hi": "शिमला मिर्च"},
        "disease_name": {"en": "Bacterial Spot", "mr": "जिवाणूजन्य ठिपके", "hi": "जीवाणु धब्बा रोग"},
        "symptoms": {
            "en": "Small circular water-soaked leaf spots turning dark brown with yellow halos; severe defoliation and blistered fruit.",
            "mr": "पानांवर पिवळ्या कडा असलेले तपकिरी डाग, पाने गळून पडणे आणि मिरचीवर खपलीसारखे फोड येणे.",
            "hi": "पत्तियों पर पीले घेरे वाले छोटे भूरे धब्बे, पत्तियां गिरना और मिर्च पर फफोले पड़ना।"
        },
        "causes": {
            "en": "Xanthomonas euvesicatoria bacterium surviving on seed surfaces and crop residue.",
            "mr": "झँथोमोनास जिवाणू; बियाणांवर आणि पिकांच्या जुन्या अवशेषांवर जिवंत राहतो.",
            "hi": "जैंथोमोनास जीवाणु, जो संक्रमित बीजों और अवशेषों में रहता है।"
        },
        "prevention": {
            "en": [
                "Use certified disease-free treated hybrid seeds.",
                "Rotate with non-solanaceous crops (avoid tomato, potato, eggplant).",
                "Use drip irrigation rather than overhead sprinklers."
            ],
            "mr": [
                "प्रमाणित व बीजप्रक्रिया केलेले संकरित बियाणे वापरा.",
                "टोमॅटो, वांगी किंवा बटाटा पिकांनंतर मिरची लावू नका (पिकांची फेरपालट करा).",
                "तुषार ऐवजी ठिबक सिंचनाचा वापर करा जेणेकरून पाने ओली राहणार नाहीत."
            ],
            "hi": [
                "उपचारित और प्रमाणित संकरित बीजों का प्रयोग करें।",
                "टमाटर, आलू और बैंगन के साथ फसल चक्र न अपनाएं।",
                "फव्वारे की जगह टपक सिंचाई का प्रयोग करें।"
            ]
        },
        "management": {
            "en": [
                "Apply copper-mancozeb bio-blend early upon symptom recognition.",
                "Remove and dispose of severely infected plant debris promptly.",
                "Consult local Krishi Vigyan Kendra for recommended sprays."
            ],
            "mr": [
                "लक्षणे दिसताच योग्य जैविक किंवा तांबेयुक्त घटकांची फवारणी करा.",
                "जास्त रोगट रोपे उपटून शेताबाहेर नष्ट करा.",
                "अधिक माहितीसाठी स्थानिक कृषी विज्ञान केंद्राशी संपर्क साधा."
            ],
            "hi": [
                "शुरुआती लक्षण दिखते ही अनुशंसित सुरक्षात्मक छिड़काव करें।",
                "संक्रमित पौधों को खेत से हटाकर नष्ट करें।",
                "स्थानीय कृषि विज्ञान केंद्र से परामर्श लें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Pepper,_bell___healthy",
        "crop": {"en": "Bell Pepper (Capsicum)", "mr": "ढोबळी मिरची (शिमला मिरची)", "hi": "शिमला मिर्च"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Lush glossy green leaves, crisp texture, absence of yellowing, spots or curling.",
            "mr": "पाने चमकदार हिरवी, टवटवीत आणि कोणत्याही डाग किंवा आकसण्यापासून मुक्त आहेत.",
            "hi": "पत्तियां चमकदार, गहरी हरी और पूरी तरह स्वस्थ हैं।"
        },
        "causes": {
            "en": "Healthy root system, optimal organic carbon in soil, and disciplined fertigation.",
            "mr": "सशक्त मुळे, जमिनीत सेंद्रिय कर्बाचे चांगले प्रमाण आणि योग्य खत व्यवस्थापन.",
            "hi": "स्वस्थ जड़ें, मिट्टी में प्रचुर जैविक कार्बन और संतुलित खाद।"
        },
        "prevention": {
            "en": [
                "Provide regular calcium-magnesium to prevent blossom end rot in fruit.",
                "Monitor for thrips and mites using yellow and blue sticky traps."
            ],
            "mr": [
                "कॅल्शियम आणि मॅग्नेशियमची कमतरता भासू देऊ नका.",
                "थ्रिप्स आणि कोळी किडींच्या नियंत्रणासाठी पिवळे व निळे चिकट सापळे लावा."
            ],
            "hi": [
                "कैल्शियम और मैग्नीशियम की संतुलित मात्रा दें।",
                "कीटों की निगरानी के लिए पीले और नीले चिपचिपे ट्रैप लगाएं।"
            ]
        },
        "management": {
            "en": ["No disease treatment needed. Maintain optimal greenhouse/field environment."],
            "mr": ["कोणत्याही उपचाराची गरज नाही. नियमित खते आणि पाणी देत राहा."],
            "hi": ["किसी उपचार की आवश्यकता नहीं है। नियमित देखभाल जारी रखें।"]
        },
        "is_healthy": True
    },
    {
        "class_name": "Potato___Early_blight",
        "crop": {"en": "Potato", "mr": "बटाटा", "hi": "आलू"},
        "disease_name": {"en": "Early Blight", "mr": "लवकर येणारा करपा (अर्ली ब्लाइट)", "hi": "अगेती झुलसा रोग (अर्ली ब्लाइट)"},
        "symptoms": {
            "en": "Concentric dark brown rings forming target-board patterns on older lower leaves, surrounded by yellow halos.",
            "mr": "खालच्या जुन्या पानांवर लक्षवेधी वर्तुळाकार (टार्गेट बोर्डसारखे) तपकिरी ठिपके आणि पिवळे वलय.",
            "hi": "निचली पुरानी पत्तियों पर सांद्रित छल्लों (टारगेट बोर्ड) जैसे भूरे धब्बे और चारों ओर पीलापन।"
        },
        "causes": {
            "en": "Alternaria solani fungus, favored by alternating wet and dry weather conditions.",
            "mr": "अल्टरनेरिया सोलानी बुरशी; आलटून-पालटून कोरडे आणि दमट हवामान असल्यास वेगाने वाढते.",
            "hi": "अल्टरनेरिया सोलानी कवक, जो बारी-बारी से गीले और सूखे मौसम में फैलता है।"
        },
        "prevention": {
            "en": [
                "Plant certified disease-free seed tubers.",
                "Maintain adequate nitrogen and potassium to avoid premature plant stress.",
                "Practice a 3-year crop rotation without solanaceous crops."
            ],
            "mr": [
                "प्रमाणित रोगमुक्त बेणे (बियाणे) वापरा.",
                "झाडावर ताण येऊ नये म्हणून संतुलित नत्र आणि पालाश द्या.",
                "बटाटा पिकाची दर ३ वर्षांनी इतर पिकांसोबत फेरपालट करा."
            ],
            "hi": [
                "प्रमाणित रोगमुक्त कंद (बीज) का ही उपयोग करें।",
                "पौधों को तनाव से बचाने के लिए उचित पोषण दें।",
                "तीन वर्षीय फसल चक्र अपनाएं।"
            ]
        },
        "management": {
            "en": [
                "Apply approved preventive protective fungicides (such as mancozeb or bio-fungicide) at first notice.",
                "Consult the Central Potato Research Institute (CPRI) or local agriculture office."
            ],
            "mr": [
                "लक्षणे दिसताच योग्य जैविक किंवा मॅन्कोझेबयुक्त बुरशीनाशक फवारा.",
                "केंद्रीय बटाटा संशोधन संस्था (CPRI) किंवा स्थानिक कृषी अधिकाऱ्यांचा सल्ला घ्या."
            ],
            "hi": [
                "शुरुआती लक्षण दिखते ही अनुशंसित कवकनाशी का छिड़काव करें।",
                "केंद्रीय आलू अनुसंधान संस्थान या कृषि विज्ञान केंद्र से संपर्क करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Potato___Late_blight",
        "crop": {"en": "Potato", "mr": "बटाटा", "hi": "आलू"},
        "disease_name": {"en": "Late Blight", "mr": "उशिरा येणारा करपा (लेट ब्लाइट)", "hi": "पछेती झुलसा रोग (लेट ब्लाइट)"},
        "symptoms": {
            "en": "Large water-soaked dark lesions on leaf tips/margins, white velvety mildew growth on underside in damp weather.",
            "mr": "पानांच्या टोकांवर मोठे तेलकट काळे डाग, दमट हवेत पानाच्या खाली पांढऱ्या बुरशीची लव, संपूर्ण झाड कुजणे.",
            "hi": "पत्तियों के सिरों पर बड़े पानीदार काले धब्बे, नम मौसम में नीचे की ओर सफेद फफूंद और पौधे का सड़ना।"
        },
        "causes": {
            "en": "Phytophthora infestans oomycete, devastating in cool (12-18°C) overcast and persistently rainy conditions.",
            "mr": "फायटोप्थोरा इन्फेस्टन्स बुरशी; थंड आणि सतत ढगाळ वा पावसाळी वातावरणात शेताचे अतोनात नुकसान करते.",
            "hi": "फाइटोफ्थोरा इन्फेस्टन्स कवक, जो ठंडे और लगातार नमी वाले मौसम में तेजी से तबाही मचाता है।"
        },
        "prevention": {
            "en": [
                "Use certified resistant potato varieties (e.g., Kufri series with late blight tolerance).",
                "Hill up soil around stems to prevent spores washing down to tubers.",
                "Avoid late evening irrigation."
            ],
            "mr": [
                "कुफरी मालिकेतील करपा प्रतिकारक बटाटा जाती निवडा.",
                "झाडांच्या बुंध्याला चांगली माती लावा जेणेकरून बुरशीचे पाणी बटाट्यांपर्यंत पोहोचणार नाही.",
                "संध्याकाळी उशिरा पाणी देणे टाळा."
            ],
            "hi": [
                "रोग प्रतिरोधी किस्में (जैसे कुफरी किस्में) लगाएं।",
                "पौधों पर मिट्टी अच्छी तरह चढ़ाएं ताकि कवक कंदों तक न पहुंचे।",
                "देर शाम सिंचाई करने से बचें।"
            ]
        },
        "management": {
            "en": [
                "Spray systemic anti-oomycete formulations immediately upon weather forecasting advisories.",
                "Destroy infected haulms 10-14 days prior to harvest to safeguard tubers.",
                "Consult local agriculture extension officer immediately; late blight spreads rapidly."
            ],
            "mr": [
                "हवामान अंदाजानुसार रोगाची शक्यता दिसताच शिफारशीत अंतर्प्रवाही बुरशीनाशकाची फवारणी करा.",
                "काढणीपूर्वी १० दिवस आधी रोगट पाने कापून नष्ट करा जेणेकरून बटाटे सुरक्षित राहतील.",
                "हा रोग वेगाने पसरत असल्याने त्वरित स्थानिक कृषी अधिकाऱ्यांचा सल्ला घ्या."
            ],
            "hi": [
                "मौसम की चेतावनी मिलते ही तुरंत अनुशंसित कवकनाशी का छिड़काव करें।",
                "खुदाई से 10-15 दिन पहले संक्रमित बेलों को काटकर नष्ट कर दें।",
                "यह रोग तेजी से फैलता है, अतः तुरंत कृषि विशेषज्ञ से संपर्क करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Potato___healthy",
        "crop": {"en": "Potato", "mr": "बटाटा", "hi": "आलू"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Vigorous composite green leaves with robust stems and no discoloration.",
            "mr": "हिरवीगार, टवटवीत पाने, मजबूत खोड आणि कोणतेही डाग नाहीत.",
            "hi": "पत्तियां पूरी तरह हरी, मजबूत और बिना किसी दाग-धब्बे के हैं।"
        },
        "causes": {
            "en": "Healthy seed material, balanced soil amendments, and proper hilling.",
            "mr": "निरोगी बियाणे, योग्य खत व्यवस्थापन आणि भर लावलेली माती.",
            "hi": "स्वस्थ बीज, संतुलित खाद और सही मिट्टी चढ़ाई।"
        },
        "prevention": {
            "en": [
                "Continue monitored drip irrigation.",
                "Inspect lower leaves weekly for early signs of blight."
            ],
            "mr": [
                "नियमित ठिबक सिंचनाने पाणी द्या.",
                "दर आठवड्याला खालच्या पानांची पाहणी करत राहा."
            ],
            "hi": [
                "नियमित सिंचाई बनाए रखें।",
                "साप्ताहिक रूप से निचली पत्तियों की जांच करें।"
            ]
        },
        "management": {
            "en": ["No chemical treatment needed. Maintain healthy canopy conditions."],
            "mr": ["कोणत्याही उपचाराची गरज नाही. नियमित आंतरमशागत चालू ठेवा."],
            "hi": ["कोई उपचार आवश्यक नहीं है। सामान्य देखभाल जारी रखें।"]
        },
        "is_healthy": True
    },
    {
        "class_name": "Raspberry___healthy",
        "crop": {"en": "Raspberry", "mr": "रासबेरी", "hi": "रास्पबेरी"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Bright serrated compound leaves, strong cane growth, absence of yellowing or rust.",
            "mr": "सशक्त पाने, उत्तम वाढणारी खोडे आणि कोणत्याही रोगाचा अभाव.",
            "hi": "स्वस्थ हरी पत्तियां, मजबूत तने और कोई रोग लक्षण नहीं।"
        },
        "causes": {
            "en": "Good soil drainage, organic mulch, and proper trellis training.",
            "mr": "चांगला पाण्याचा निचरा, सेंद्रिय आच्छादन आणि योग्य आधार.",
            "hi": "उचित जल निकासी, जैविक खाद और सहारा प्रणाली।"
        },
        "prevention": {
            "en": [
                "Prune out spent floricanes after fruit harvest.",
                "Keep base of plants well-ventilated to avoid humidity."
            ],
            "mr": [
                "फळ तोडणीनंतर जुनी वाळलेली खोडे छाटून टाका.",
                "झाडांच्या मुळांशी हवा खेळती राहील याची काळजी घ्या."
            ],
            "hi": [
                "फल तुड़ाई के बाद पुरानी शाखाओं की छंटाई करें।",
                "पौधों के आधार पर हवा का आवागमन सुनिश्चित करें।"
            ]
        },
        "management": {
            "en": ["No curative action required."],
            "mr": ["कोणत्याही उपचाराची गरज नाही."],
            "hi": ["किसी उपचार की आवश्यकता नहीं है।"]
        },
        "is_healthy": True
    },
    {
        "class_name": "Soybean___healthy",
        "crop": {"en": "Soybean", "mr": "सोयाबीन", "hi": "सोयाबीन"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Trifoliate leaves with vibrant green coloration, uniform development, no chlorosis or necrosis.",
            "mr": "हिरवीगार तीन पानांची रचना (त्रिपर्णी), समतोल वाढ आणि पानांवर कोणताही पिवळेपणा नाही.",
            "hi": "तीन पत्तों का स्वस्थ हरा समूह, एक समान विकास और कोई रोग लक्षण नहीं।"
        },
        "causes": {
            "en": "Effective Rhizobium root nodulation, balanced phosphorus, and weed control.",
            "mr": "मुळांवरील रायझोबियम गाठींचे उत्तम कार्य, स्फुरद खताचा समतोल आणि वेळेवर तणनियंत्रण.",
            "hi": "जड़ों में राइजोबियम ग्रंथियों का उचित विकास और संतुलित पोषण।"
        },
        "prevention": {
            "en": [
                "Inoculate seeds with Rhizobium culture before sowing.",
                "Ensure drainage channels to prevent waterlogging during monsoon showers."
            ],
            "mr": [
                "पेरणीपूर्वी बियाणाला रायझोबियम जिवाणू संवर्धकाची बीजप्रक्रिया करा.",
                "पावसाळ्यात शेतात पाणी साचणार नाही यासाठी चर काढून पाण्याचा निचरा करा."
            ],
            "hi": [
                "बुवाई से पहले बीजों का राइजोबियम संवर्धन से उपचार करें।",
                "खेत में जलभराव रोकने के लिए उचित जल निकासी रखें।"
            ]
        },
        "management": {
            "en": ["No action required. Monitor for pod borers and rust at pod formation stage."],
            "mr": ["कोणत्याही उपचाराची गरज नाही. शेंगा भरताना कीड व तांबेऱ्यावर लक्ष ठेवा."],
            "hi": ["कोई उपचार आवश्यक नहीं है। फलियां बनते समय कीटों की निगरानी करें।"]
        },
        "is_healthy": True
    },
    {
        "class_name": "Squash___Powdery_mildew",
        "crop": {"en": "Squash (Cucurbits)", "mr": "भोपळा (कडू/गोड भोपळा)", "hi": "कद्दू (कुम्हड़ा)"},
        "disease_name": {"en": "Powdery Mildew", "mr": "भुरी रोग (पावडरी मिल्ड्यू)", "hi": "चूर्णिल आसिता (पाउडरी मिल्ड्यू)"},
        "symptoms": {
            "en": "Talcum powder-like white fungal patches on leaf surfaces and petioles; leaves turn yellow and crisp prematurely.",
            "mr": "पानांवर आणि देठांवर पांढऱ्या पावडरसारखे थर जमणे, पाने पिवळी पडून पापडासारखी वाळणे.",
            "hi": "पत्तियों और डंठल पर सफेद पाउडर जैसी परत बन जाना, पत्तियां पीली होकर सूखना।"
        },
        "causes": {
            "en": "Podosphaera xanthii fungus, spreading rapidly in dry warm days accompanied by humid nights.",
            "mr": "पोडोस्फेरा बुरशी; उबदार दिवस आणि दमट रात्री असल्यास प्रादुर्भाव वेगाने वाढतो.",
            "hi": "पोडोस्फेरा कवक, जो दिन की गर्मी और रात की नमी में तेजी से फैलता है।"
        },
        "prevention": {
            "en": [
                "Select resistant squash or pumpkin hybrids.",
                "Space plants generously to promote rapid drying of foliage.",
                "Apply diluted milk or potassium bicarbonate spray as an organic preventive."
            ],
            "mr": [
                "भुरी रोगास प्रतिकारक संकरित जातींची लागवड करा.",
                "वेलींमध्ये पुरेशी मोकळी जागा ठेवा जेणेकरून ऊन आणि हवा मिळेल.",
                "सेंद्रिय उपाय म्हणून पोटॅशियम बायकार्बोनेट किंवा ताकाची प्रतिबंधक फवारणी करा."
            ],
            "hi": [
                "प्रतिरोधी संकरित बीजों का चुनाव करें।",
                "पौधों के बीच पर्याप्त दूरी रखें ताकि हवा मिल सके।",
                "जैविक बचाव के लिए पोटेशियम बाइकार्बोनेट या छाछ का छिड़काव करें।"
            ]
        },
        "management": {
            "en": [
                "Apply sulfur-based or neem formulations at initial appearance of white talc spots.",
                "Remove and bury heavily infected older leaves.",
                "Consult local agriculture extension officer before using systemic fungicides."
            ],
            "mr": [
                "पांढरे डाग दिसू लागताच विद्राव्य गंधक किंवा निंबोळी अर्काची फवारणी करा.",
                "जास्त बाधित झालेली जुनी पाने तोडून जमिनीत पुरा.",
                "रासायनिक बुरशीनाशकांसाठी स्थानिक कृषी तज्ज्ञांचा सल्ला घ्या."
            ],
            "hi": [
                "सफेद धब्बे दिखते ही गंधक या नीम आधारित घोल का छिड़काव करें।",
                "अधिक संक्रमित पत्तियों को हटाकर नष्ट करें।",
                "रासायनिक उपचार से पहले कृषि विज्ञान केंद्र से संपर्क करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Strawberry___Leaf_scorch",
        "crop": {"en": "Strawberry", "mr": "स्ट्रॉबेरी", "hi": "स्ट्रॉबेरी"},
        "disease_name": {"en": "Leaf Scorch", "mr": "पाने करपणे (लीफ स्कॉर्च)", "hi": "पत्ती झुलसा (लीफ स्कॉर्च)"},
        "symptoms": {
            "en": "Irregular dark purple to brown blotches across leaves; leaf margins curl upward and appear scorched by fire.",
            "mr": "पानांवर जांभळट-तपकिरी डाग, पानांच्या कडा वरच्या बाजूला वळणे व पान आगीत भाजल्यासारखे दिसणे.",
            "hi": "पत्तियों पर बैंगनी-भूरे अनियमित धब्बे, पत्तियां ऊपर की ओर मुड़ना और जली हुई दिखना।"
        },
        "causes": {
            "en": "Diplocarpon earlianum fungus overwintering on surviving green leaves and mulch.",
            "mr": "डिप्लोकार्पॉन अर्लियानम बुरशी; जुनी पाने आणि ओल्या अवशेषांवर जिवंत राहते.",
            "hi": "डिप्लोकार्पोन कवक, जो पुरानी पत्तियों और गीली घास में जीवित रहता है।"
        },
        "prevention": {
            "en": [
                "Plant certified certified virus-free runners.",
                "Avoid overhead irrigation; use drip lines under plastic mulch.",
                "Rake away and discard infected foliage post-harvest."
            ],
            "mr": [
                "प्रमाणित आणि रोगमुक्त स्ट्रॉबेरीचे रनर्स (रोपे) लावा.",
                "पानांवर पाणी उडणार नाही यासाठी प्लास्टिक आच्छादनाखाली ठिबक सिंचन वापरा.",
                "हंगाम संपल्यावर जुनी रोगट पाने गोळा करून नष्ट करा."
            ],
            "hi": [
                "प्रमाणित रोगमुक्त पौधे ही लगाएं।",
                "टपक सिंचाई का प्रयोग करें ताकि पत्तियां गीली न हों।",
                "फसल के बाद पुरानी रोगग्रस्त पत्तियों को खेत से निकाल दें।"
            ]
        },
        "management": {
            "en": [
                "Apply copper-based or approved bio-fungicide protective sprays in early spring.",
                "Consult the local horticulture department or KVK."
            ],
            "mr": [
                "सुरुवातीला तांबेयुक्त किंवा जैविक बुरशीनाशकाची फवारणी करा.",
                "स्थानिक फलोत्पादन विभाग किंवा कृषी विज्ञान केंद्राचा सल्ला घ्या."
            ],
            "hi": [
                "शुरुआती मौसम में कॉपर आधारित या जैविक कवकनाशी का छिड़काव करें।",
                "स्थानीय बागवानी विभाग या कृषि वैज्ञानिक से संपर्क करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Strawberry___healthy",
        "crop": {"en": "Strawberry", "mr": "स्ट्रॉबेरी", "hi": "स्ट्रॉबेरी"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Deep green trifoliate leaves with healthy serrated edges and vigorous crowns.",
            "mr": "गडद हिरवी त्रिपर्णी पाने, निरोगी दातेरी कडा आणि सशक्त बुंधा.",
            "hi": "गहरी हरी, कटीली किनारों वाली स्वस्थ पत्तियां।"
        },
        "causes": {
            "en": "Proper soil drainage, acidic sandy loam soil, and drip fertigation.",
            "mr": "उत्कृष्ट निचरा, योग्य वाफसा आणि ठिबक सिंचनातून खते.",
            "hi": "उचित जल निकासी वाली भुरभुरी मिट्टी और संतुलित पोषण।"
        },
        "prevention": {
            "en": [
                "Maintain clean plastic or straw mulch under plants.",
                "Monitor runners regularly for spider mites."
            ],
            "mr": [
                "झाडांखाली स्वच्छ प्लास्टिक किंवा पेंढ्याचे आच्छादन ठेवा.",
                "लाल कोळी किडीचा प्रादुर्भाव तपासा."
            ],
            "hi": [
                "पौधों के नीचे साफ प्लास्टिक या पुआल की मल्चिंग रखें।",
                "लाल मकड़ी की निगरानी करें।"
            ]
        },
        "management": {
            "en": ["No action needed. Continue routine fertigation."],
            "mr": ["कोणत्याही उपचाराची गरज नाही. नियमित निगा राखा."],
            "hi": ["कोई उपचार आवश्यक नहीं है। सामान्य देखभाल जारी रखें।"]
        },
        "is_healthy": True
    },
    {
        "class_name": "Tomato___Bacterial_spot",
        "crop": {"en": "Tomato", "mr": "टोमॅटो", "hi": "टमाटर"},
        "disease_name": {"en": "Bacterial Spot", "mr": "जिवाणूजन्य ठिपके (बॅक्टेरियल स्पॉट)", "hi": "जीवाणु धब्बा रोग (बैक्टीरियल स्पॉट)"},
        "symptoms": {
            "en": "Small dark water-soaked greasy spots on leaves; spots dry out, causing defoliation; scabby spots on fruit.",
            "mr": "पानांवर तेलकट काळे बारीक डाग, पाने सुकणे आणि फळांवर खरुजसारखे डाग पडणे.",
            "hi": "पत्तियों पर छोटे काले पानीदार चिकने धब्बे, पत्तियां सूखना और फलों पर पपड़ीदार धब्बे बनना।"
        },
        "causes": {
            "en": "Xanthomonas perforans bacterium, flourishing in warm, rainy, and windy conditions.",
            "mr": "झँथोमोनास जिवाणू; उबदार, पावसाळी आणि वादळी हवेत वेगाने पसरतो.",
            "hi": "जैंथोमोनास जीवाणु, जो गर्म, नम और तेज हवा वाले मौसम में फैलता है।"
        },
        "prevention": {
            "en": [
                "Use certified disease-free treated hybrid tomato seeds.",
                "Avoid overhead irrigation; utilize drip irrigation systems.",
                "Practice a two-year crop rotation away from solanaceous plants."
            ],
            "mr": [
                "प्रमाणित व प्रक्रिया केलेले संकरित बियाणे वापरा.",
                "पानांवर पाणी उडणार नाही म्हणून ठिबक सिंचनाचा वापर करा.",
                "टोमॅटो पिकाची इतर पिकांसोबत दर दोन वर्षांनी फेरपालट करा."
            ],
            "hi": [
                "प्रमाणित और उपचारित संकरित बीजों का प्रयोग करें।",
                "फव्वारा सिंचाई से बचें और टपक सिंचाई अपनाएं।",
                "टमाटर के बाद अन्य कुल की फसलें लगाएं।"
            ]
        },
        "management": {
            "en": [
                "Spray copper hydroxide combined with an organic bactericide at early onset.",
                "Discard severely infected seedlings immediately.",
                "Consult local Krishi Vigyan Kendra before chemical treatment."
            ],
            "mr": [
                "सुरुवातीला कॉपरयुक्त जिवाणूनाशकाची प्रतिबंधक फवारणी करा.",
                "जास्त रोगट रोपे त्वरित उपटून नष्ट करा.",
                "कोणत्याही रासायनिक उपायासाठी कृषी विज्ञान केंद्राचा सल्ला घ्या."
            ],
            "hi": [
                "शुरुआती अवस्था में कॉपर युक्त घोल का छिड़काव करें।",
                "संक्रमित पौधों को तुरंत खेत से हटा दें।",
                "कृषि विज्ञान केंद्र के विशेषज्ञों से परामर्श लें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Tomato___Early_blight",
        "crop": {"en": "Tomato", "mr": "टोमॅटो", "hi": "टमाटर"},
        "disease_name": {"en": "Early Blight", "mr": "लवकर येणारा करपा (अर्ली ब्लाइट)", "hi": "अगेती झुलसा (अर्ली ब्लाइट)"},
        "symptoms": {
            "en": "Target-like dark brown concentric rings on older leaves, surrounded by yellow chlorotic zone.",
            "mr": "खालच्या जुन्या पानांवर चक्राकार (टार्गेट बोर्डसारखे) तपकिरी डाग आणि पानाच्या कडा पिवळ्या पडणे.",
            "hi": "पुरानी पत्तियों पर गोल चक्र जैसे गहरे भूरे धब्बे और चारों ओर पीलापन।"
        },
        "causes": {
            "en": "Alternaria linariae (solani) fungus persisting in old crop residue and volunteer plants.",
            "mr": "अल्टरनेरिया बुरशी; शेतातील जुने अवशेष व तणांवर टिकून राहून उबदार दमट हवेत पसरते.",
            "hi": "अल्टरनेरिया कवक, जो पुरानी फसल के अवशेषों और नमी में तेजी से फैलता है।"
        },
        "prevention": {
            "en": [
                "Mulch around tomato bases to prevent soil splashing onto lower foliage.",
                "Prune the bottom 12 inches of leaves as plants grow to reduce humidity.",
                "Stake plants for upright growth and good sunlight penetration."
            ],
            "mr": [
                "माती पानांवर उडू नये म्हणून झाडांच्या बुंध्याभोवती मल्चिंग करा.",
                "जमिनीलगतची खालची पाने छाटून हवा खेळती ठेवा.",
                "झाडांना काठ्या किंवा तारेचा आधार देऊन वर वाढवा."
            ],
            "hi": [
                "मिट्टी का पानी पत्तियों पर न पड़े, इसके लिए मल्चिंग करें।",
                "जमीन से 1 फीट ऊंचाई तक की निचली पत्तियों की छंटाई करें।",
                "पौधों को डंडों या तारों के सहारे ऊपर बांधें।"
            ]
        },
        "management": {
            "en": [
                "Apply protective bio-fungicide or chlorothalonil/mancozeb upon first concentric spot.",
                "Consult local agriculture officer for region-approved spray schedule."
            ],
            "mr": [
                "डाग दिसताच मॅन्कोझेब किंवा जैविक बुरशीनाशक फवारा.",
                "स्थानिक कृषी अधिकाऱ्यांच्या मार्गदर्शनाने योग्य औषधांची फवारणी करा."
            ],
            "hi": [
                "धब्बे दिखते ही अनुशंसित कवकनाशी का छिड़काव करें।",
                "स्थानीय कृषि अधिकारी से समय पर सलाह लें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Tomato___Late_blight",
        "crop": {"en": "Tomato", "mr": "टोमॅटो", "hi": "टमाटर"},
        "disease_name": {"en": "Late Blight", "mr": "उशिरा येणारा करपा (लेट ब्लाइट)", "hi": "पछेती झुलसा (लेट ब्लाइट)"},
        "symptoms": {
            "en": "Large water-soaked gray-green lesions turning brown; white fungal fluff underneath leaves during cool humid mornings.",
            "mr": "पानांवर मोठे तेलकट डाग, सकाळी पाठीमागे पांढऱ्या बुरशीची वाढ, फळांवर कडक तपकिरी चट्टे पडणे.",
            "hi": "पत्तियों पर बड़े पानीदार भूरे धब्बे, पत्ती के नीचे सफेद फफूंद और फलों का भूरा होकर सड़ना।"
        },
        "causes": {
            "en": "Phytophthora infestans oomycete thriving under cool (15-20°C) and persistently wet conditions.",
            "mr": "फायटोप्थोरा बुरशी; थंड आणि सततच्या पावसाळी किंवा दाट धुक्याच्या वातावरणात वेगाने पसरते.",
            "hi": "फाइटोफ्थोरा कवक, जो ठंड और लगातार बारिश या कोहरे में तेजी से तबाही मचाता है।"
        },
        "prevention": {
            "en": [
                "Plant late-blight resistant tomato hybrids.",
                "Ensure maximum field ventilation and trellis systems.",
                "Do not plant tomatoes next to potato fields."
            ],
            "mr": [
                "लेट ब्लाइट रोगास सहनशील संकरित वाण लावा.",
                "झाडांना योग्य आधार देऊन हवा खेळती ठेवा.",
                "टोमॅटो शेताजवळ बटाट्याची लागवड करू नका."
            ],
            "hi": [
                "रोग प्रतिरोधी संकरित किस्में लगाएं।",
                "पौधों को सहारा देकर हवा का आवागमन बनाए रखें।",
                "आलू के खेत के पास टमाटर न लगाएं।"
            ]
        },
        "management": {
            "en": [
                "Apply systemic fungicides promptly at weather alert stage before epidemic onset.",
                "Remove and bag badly infected vines; do not compost them.",
                "Consult local Krishi Vigyan Kendra (KVK) immediately."
            ],
            "mr": [
                "हवामानात बदल होऊन धुक्याची शक्यता दिसताच प्रतिबंधक बुरशीनाशकाची फवारणी करा.",
                "जास्त बाधित झाडे उपटून पिशवीत भरून नष्ट करा; कंपोस्ट खतात टाकू नका.",
                "त्वरित कृषी विज्ञान केंद्राशी संपर्क साधा."
            ],
            "hi": [
                "मौसम खराब होते ही तुरंत अनुशंसित कवकनाशी का छिड़काव करें।",
                "संक्रमित पौधों को उखाड़कर नष्ट करें, खाद में न डालें।",
                "तुरंत कृषि विज्ञान केंद्र के वैज्ञानिकों से संपर्क करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Tomato___Leaf_Mold",
        "crop": {"en": "Tomato", "mr": "टोमॅटो", "hi": "टमाटर"},
        "disease_name": {"en": "Leaf Mold", "mr": "पानांवरील काजळी (लीफ मोल्ड)", "hi": "पत्ती फफूंद (लीफ मोल्ड)"},
        "symptoms": {
            "en": "Pale green or yellow spots on upper leaf surfaces; olive-green to grayish velvety mold on undersides.",
            "mr": "पानांच्या वरच्या भागावर पिवळसर डाग आणि खालील भागावर ऑलिव्ह-हिरवट किंवा राखाडी मखमली बुरशीचा थर.",
            "hi": "पत्तियों की ऊपरी सतह पर हल्के पीले धब्बे और निचली सतह पर जैतून-हरे रंग की मखमली फफूंद।"
        },
        "causes": {
            "en": "Passalora fulva fungus, extremely common in high humidity (above 85%) conditions and polyhouses.",
            "mr": "पासालोरा फुल्व्हा बुरशी; विशेषतः शेडनेट आणि पॉलिहाऊसमध्ये जास्त आर्द्रता (८५% पेक्षा जास्त) असल्यास वाढते.",
            "hi": "पासालोरा कवक, जो पॉलीहाउस या अधिक नमी (85% से अधिक) वाले वातावरण में फैलता है।"
        },
        "prevention": {
            "en": [
                "Improve polyhouse ventilation using side exhaust fans and ridge vents.",
                "Avoid late evening watering to ensure leaves dry before dusk.",
                "Space plants sufficiently to lower canopy humidity."
            ],
            "mr": [
                "पॉलिहाऊसमध्ये हवा खेळती ठेवण्यासाठी फॅन व व्हेंटिलेशनची सोय ठेवा.",
                "संध्याकाळी उशिरा पाणी देणे टाळा जेणेकरून रात्री पाने सुकी राहतील.",
                "झाडांमध्ये पुरेसे अंतर ठेवा."
            ],
            "hi": [
                "पॉलीहाउस में हवा के आवागमन का उचित प्रबंध करें।",
                "देर शाम पानी देने से बचें ताकि पत्तियां रात में सूखी रहें।",
                "पौधों के बीच पर्याप्त दूरी रखें।"
            ]
        },
        "management": {
            "en": [
                "Prune lower infected foliage to lower spore concentrations.",
                "Apply approved protective copper or bio-fungicide sprays under agronomist advice."
            ],
            "mr": [
                "रोगट झालेली खालची पाने कापून नष्ट करा.",
                "कृषी तज्ज्ञांच्या सल्ल्याने कॉपर किंवा योग्य जैविक बुरशीनाशक फवारा."
            ],
            "hi": [
                "संक्रमित निचली पत्तियों को काटकर नष्ट करें।",
                "कृषि विशेषज्ञ की सलाह पर कॉपर या जैविक कवकनाशी का छिड़काव करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Tomato___Septoria_leaf_spot",
        "crop": {"en": "Tomato", "mr": "टोमॅटो", "hi": "टमाटर"},
        "disease_name": {"en": "Septoria Leaf Spot", "mr": "सेप्टोरिया पानांवरील ठिपके", "hi": "सेप्टोरिया पत्ती धब्बा रोग"},
        "symptoms": {
            "en": "Numerous small circular spots with gray or white centers and dark brown margins; tiny black speckles in center.",
            "mr": "पानांवर असंख्य बारीक गोलाकार डाग ज्यांचे मध्य पांढरट-राखाडी आणि कडा तपकिरी असतात.",
            "hi": "पत्तियों पर कई छोटे गोल धब्बे, जिनके बीच का भाग धूसर और किनारे गहरे भूरे होते हैं।"
        },
        "causes": {
            "en": "Septoria lycopersici fungus, stimulated by warm temperatures and frequent rains.",
            "mr": "सेप्टोरिया लायकोपरसिकी बुरशी; उबदार हवा आणि सततच्या पावसात प्रादुर्भाव वाढतो.",
            "hi": "सेप्टोरिया कवक, जो गर्म मौसम और बारिश के पानी के छींटों से फैलता है।"
        },
        "prevention": {
            "en": [
                "Remove and destroy weeds of the nightshade family.",
                "Mulch around soil beds to prevent rain-splashed fungal spores.",
                "Do not handle tomato plants when leaves are wet."
            ],
            "mr": [
                "शेतातील सोलानेसी कुळातील तण काढून नष्ट करा.",
                "माती उडू नये म्हणून आच्छादन (मल्चिंग) वापरा.",
                "पाने ओली असताना पिकांमध्ये काम करणे टाळा."
            ],
            "hi": [
                "खेत के आसपास के खरपतवार नष्ट करें।",
                "मिट्टी के छींटों से बचाव के लिए मल्चिंग करें।",
                "पत्तियां गीली होने पर पौधों को न छुएं।"
            ]
        },
        "management": {
            "en": [
                "Prune lower leaves that display early spotting.",
                "Apply copper-based bio-fungicide as soon as spots develop.",
                "Consult local agriculture extension officer for chemical control options."
            ],
            "mr": [
                "सुरुवातीला डाग दिसलेली खालची पाने छाटून टाका.",
                "योग्य तांबेयुक्त किंवा जैविक बुरशीनाशक फवारा.",
                "रासायनिक उपचारासाठी स्थानिक कृषी अधिकाऱ्यांशी संपर्क साधा."
            ],
            "hi": [
                "शुरुआती धब्बे वाली निचली पत्तियों को छांटें।",
                "कॉपर युक्त कवकनाशी का छिड़काव करें।",
                "उचित सलाह के लिए कृषि विज्ञान केंद्र से संपर्क करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Tomato___Spider_mites_Two-spotted_spider_mite",
        "crop": {"en": "Tomato", "mr": "टोमॅटो", "hi": "टमाटर"},
        "disease_name": {"en": "Spider Mites (Two-Spotted Spider Mite)", "mr": "लाल कोळी (दोन-ठिपक्यांचा कोळी)", "hi": "लाल मकड़ी (दो धब्बे वाली मकड़ी)"},
        "symptoms": {
            "en": "Fine yellow stippling or speckling on leaves, accompanied by fine silky webbing on undersides; leaves turn bronze and dry.",
            "mr": "पानांवर बारीक पिवळसर ठिपके, पाठीमागे बारीक जाळे आणि पाने तांबूस पडून वाळणे.",
            "hi": "पत्तियों पर बारीक पीले बिंदु, नीचे की तरफ बारीक जाला और पत्तियों का तांबे जैसा होकर सूखना।"
        },
        "causes": {
            "en": "Tetranychus urticae mite pests multiplying exponentially in hot, dry, and dusty weather.",
            "mr": "टेट्रानिकस उर्टिके (लाल कोळी); अत्यंत उष्ण, कोरड्या आणि धुळीच्या वातावरणात वेगाने वाढतात.",
            "hi": "टेट्रानिकस उर्टिकाई मकड़ी कीट, जो गर्म, शुष्क और धूल भरे मौसम में तेजी से पनपते हैं।"
        },
        "prevention": {
            "en": [
                "Maintain adequate irrigation to avoid plant water stress.",
                "Sprinkle water on field pathways to suppress dust.",
                "Preserve predatory mites and ladybugs by avoiding harsh broad-spectrum insecticides."
            ],
            "mr": [
                "झाडांना पाण्याचा ताण पडू देऊ नका.",
                "धूळ उडू नये म्हणून शेतातील रस्त्यांवर पाणी मारा.",
                "मित्रकिडींचे (जसे ढालकिडे) रक्षण करण्यासाठी तीव्र कीटकनाशके टाळा."
            ],
            "hi": [
                "पौधों में पानी की कमी न होने दें।",
                "धूल नियंत्रण के लिए रास्तों पर पानी का छिड़काव करें।",
                "मित्र कीटों की सुरक्षा के लिए अंधाधुंध कीटनाशक छिड़काव से बचें।"
            ]
        },
        "management": {
            "en": [
                "Spray neem oil formulation (10,000 ppm) or insecticidal soap on undersides of leaves.",
                "Apply approved acaricide/miticide in consultation with local Krishi Vigyan Kendra."
            ],
            "mr": [
                "पानांच्या खाली निंबोळी अर्क (१०,००० पीपीएम) किंवा साबणाच्या द्रावणाची फवारणी करा.",
                "तीव्र प्रादुर्भावात स्थानिक कृषी विज्ञान केंद्राच्या सल्ल्याने कोळीनाशक फवारा."
            ],
            "hi": [
                "पत्तियों के नीचे नीम तेल या साबुन के घोल का छिड़काव करें।",
                "अधिक प्रकोप होने पर कृषि वैज्ञानिक की सलाह से मकड़ीनाशक का प्रयोग करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Tomato___Target_Spot",
        "crop": {"en": "Tomato", "mr": "टोमॅटो", "hi": "टमाटर"},
        "disease_name": {"en": "Target Spot", "mr": "टार्गेट स्पॉट", "hi": "टारगेट स्पॉट रोग"},
        "symptoms": {
            "en": "Brown circular lesions with subtle concentric rings and light brown centers on leaves, stems, and fruit.",
            "mr": "पानांवर, खोडावर आणि फळांवर फिकट मध्य असलेले वर्तुळाकार तपकिरी ठिपके.",
            "hi": "पत्तियों, तनों और फलों पर हल्के केंद्र वाले गोल भूरे चक्राकार धब्बे।"
        },
        "causes": {
            "en": "Corynespora cassiicola fungus, thriving in warm, tropical, high-humidity regions.",
            "mr": "कोरिनीस्पोरा कॅसीकोला बुरशी; उष्ण आणि दमट हवामानात वेगाने पसरते.",
            "hi": "कोरिनीस्पोरा कवक, जो गर्म और उमस भरे वातावरण में फैलता है।"
        },
        "prevention": {
            "en": [
                "Provide ample spacing between rows and stake vines securely.",
                "Prune lower suckers to ensure adequate airflow.",
                "Avoid overhead irrigation to minimize leaf wetness."
            ],
            "mr": [
                "ओळींमध्ये पुरेसे अंतर ठेवा आणि झाडांना नीट बांधून ठेवा.",
                "हवा खेळती राहण्यासाठी खालचे अनावश्यक फुटवे काढा.",
                "पानांवर पाणी साचणार नाही अशा ठिबक सिंचनाचा वापर करा."
            ],
            "hi": [
                "कतारों में उचित दूरी रखें और पौधों को सहारा दें।",
                "हवा के लिए निचली अनावश्यक शाखाओं को हटाएं।",
                "पत्तियों को सूखा रखने के लिए टपक सिंचाई का प्रयोग करें।"
            ]
        },
        "management": {
            "en": [
                "Apply preventive protective bio-fungicide sprays at early bloom.",
                "Remove fallen infected leaves from around the plant base.",
                "Seek chemical recommendations from local agricultural extension office."
            ],
            "mr": [
                "फुलोऱ्याच्या सुरुवातीला जैविक बुरशीनाशकाची फवारणी करा.",
                "झाडाखाली पडलेली रोगट पाने काढून नष्ट करा.",
                "स्थानिक कृषी कार्यालयाच्या सल्ल्याने योग्य उपाययोजना करा."
            ],
            "hi": [
                "फूल आने की शुरुआत में जैविक कवकनाशी का छिड़काव करें।",
                "पेड़ के नीचे गिरी रोगग्रस्त पत्तियों को हटा दें।",
                "उचित रासायनिक उपचार के लिए कृषि विज्ञान केंद्र से संपर्क करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Tomato___Tomato_Yellow_Leaf_Curl_Virus",
        "crop": {"en": "Tomato", "mr": "टोमॅटो", "hi": "टमाटर"},
        "disease_name": {"en": "Tomato Yellow Leaf Curl Virus (TYLCV)", "mr": "टोमॅटोवरील पर्णगुच्छ / पिवळा चुरडा-मुरडा (TYLCV)", "hi": "टमाटर का पीला पत्ती कुंचन वायरस (TYLCV)"},
        "symptoms": {
            "en": "Upward curling and cupping of leaves, yellowing of leaf margins, severe plant stunting, and flower drop without fruit set.",
            "mr": "पाने वरच्या दिशेने वाटीसारखी वळणे, कडा पिवळ्या पडणे, रोपांची वाढ खुंटणे आणि फुले गळून फळ न धरणे.",
            "hi": "पत्तियों का ऊपर की ओर मुड़ना (कप जैसा बनना), किनारों का पीला पड़ना, पौधे का बौना रह जाना और फूल गिरना।"
        },
        "causes": {
            "en": "Begomovirus transmitted persistently by the silverleaf whitefly (Bemisia tabaci).",
            "mr": "बेगोमोव्हायरस विषाणू; पांढऱ्या माशीद्वारे (व्हाईटफ्लाय) एका झाडावरून दुसऱ्या झाडावर पसरतो.",
            "hi": "बेगोमोवायरस, जो सफेद मक्खी (व्हाइटफ्लाई) कीट द्वारा फैलता है।"
        },
        "prevention": {
            "en": [
                "Install 40-50 mesh insect-proof netting in seedling nursery.",
                "Erect yellow sticky traps (15-20 traps per acre) to trap whiteflies.",
                "Plant virus-tolerant hybrid varieties with Ty genes."
            ],
            "mr": [
                "रोपवाटिकेत ४०-५० मेशची कीटक प्रतिबंधक जाळी वापरा.",
                "पांढऱ्या माशीच्या नियंत्रणासाठी एकरी १५-२० पिवळे चिकट सापळे लावा.",
                "व्हायरस प्रतिकारक (Ty जनुक असलेल्या) संकरित जातींची लागवड करा."
            ],
            "hi": [
                "नर्सरी में कीट-रोधी जाली (नेट) का प्रयोग करें।",
                "सफेद मक्खी की रोकथाम के लिए प्रति एकड़ 15-20 पीले चिपचिपे ट्रैप लगाएं।",
                "वायरस प्रतिरोधी संकरित किस्मों का चयन करें।"
            ]
        },
        "management": {
            "en": [
                "Rogue out and destroy infected stilted plants immediately to curb spread.",
                "Spray neem oil formulation or approved systemic vector control under local KVK advice."
            ],
            "mr": [
                "रोगट झालेली झाडे त्वरित उपटून जमिनीत गाडून टाका जेणेकरून विषाणू पसरणार नाही.",
                "पांढऱ्या माशीच्या नियंत्रणासाठी निंबोळी अर्क किंवा कृषी सल्ल्याने योग्य कीटकनाशक फवारा."
            ],
            "hi": [
                "संक्रमित पौधों को तुरंत उखाड़कर नष्ट करें ताकि फैलाव रुके।",
                "सफेद मक्खी के नियंत्रण हेतु नीम तेल या अनुशंसित कीटनाशक का छिड़काव करें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Tomato___Tomato_mosaic_virus",
        "crop": {"en": "Tomato", "mr": "टोमॅटो", "hi": "टमाटर"},
        "disease_name": {"en": "Tomato Mosaic Virus (ToMV)", "mr": "टोमॅटो मोझॅक विषाणू (मिरगी)", "hi": "टमाटर मोज़ेक वायरस (ToMV)"},
        "symptoms": {
            "en": "Mottled alternating light and dark green patterns on leaves, curled fern-like foliage, and internal browning of fruit.",
            "mr": "पानांवर फिकट व गडद हिरव्या रंगाचे चट्टे (मोझॅक), पाने आकसून लहान होणे आणि फळांवर तपकिरी चट्टे.",
            "hi": "पत्तियों पर हल्के और गहरे हरे रंग के चितकबरे धब्बे, पत्तियों का सिकुड़ना और फलों में विकृति।"
        },
        "causes": {
            "en": "Tobamovirus spread mechanically by hands, tools, grafting shears, and contaminated tobacco products.",
            "mr": "टोबॅमोव्हायरस विषाणू; हातांचा स्पर्श, अवजारे, कपडे आणि तंबाखूच्या संपर्कामुळे सहज पसरतो.",
            "hi": "टोबामोवायरस, जो हाथों, औजारों और तंबाकू के संपर्क से तेजी से फैलता है।"
        },
        "prevention": {
            "en": [
                "Wash hands with soap and water before handling plants; prohibit smoking/chewing tobacco in fields.",
                "Disinfect pruners and stakes with a 10% trisodium phosphate or bleach solution.",
                "Select certified resistant cultivars with Tm-2 gene."
            ],
            "mr": [
                "पिकात काम करण्यापूर्वी हात साबणाने स्वच्छ धुवा; शेतात तंबाखू/गुटखा खाणे टाळा.",
                "छाटणीची अवजारे आणि काठ्या निर्जंतुक द्रावणाने स्वच्छ करा.",
                "मोझॅक प्रतिकारक संकरित जातींची निवड करा."
            ],
            "hi": [
                "खेत में काम करने से पहले साबुन से हाथ धोएं; तंबाकू का सेवन न करें।",
                "छंटाई के औजारों को नियमित रूप से सैनिटाइज करें।",
                "रोग प्रतिरोधी किस्मों की बुवाई करें।"
            ]
        },
        "management": {
            "en": [
                "There is no chemical cure for virus infections. Carefully remove and burn infected plants.",
                "Consult local agriculture extension officer for sanitation protocols."
            ],
            "mr": [
                "विषाणूवर कोणतेही रासायनिक औषध नाही. बाधित झाडे काळजीपूर्वक उपटून जाळून टाका.",
                "अधिक मार्गदर्शनासाठी स्थानिक कृषी अधिकाऱ्यांशी संपर्क साधा."
            ],
            "hi": [
                "वायरस का कोई रासायनिक इलाज नहीं है। संक्रमित पौधों को तुरंत उखाड़कर नष्ट करें।",
                "सुरक्षा नियमों के लिए कृषि वैज्ञानिक से मार्गदर्शन लें।"
            ]
        },
        "is_healthy": False
    },
    {
        "class_name": "Tomato___healthy",
        "crop": {"en": "Tomato", "mr": "टोमॅटो", "hi": "टमाटर"},
        "disease_name": {"en": "Healthy Leaf", "mr": "निरोगी पान", "hi": "स्वस्थ पत्ती"},
        "symptoms": {
            "en": "Uniform dark green compound leaves, firm erect petioles, free from spots or insect feeding punctures.",
            "mr": "पाने एकसारखी गडद हिरवी, देठ ताठ आणि पानांवर कोणतेही डाग किंवा कीड नाही.",
            "hi": "पत्तियां एक समान गहरी हरी, मजबूत और पूरी तरह रोगमुक्त हैं।"
        },
        "causes": {
            "en": "Balanced NPK fertility, well-managed drip fertigation, and proactive crop hygiene.",
            "mr": "समतोल खत व्यवस्थापन, ठिबक सिंचन आणि शेतातील नियमित स्वच्छता.",
            "hi": "संतुलित पोषण, उचित टपक सिंचाई और खेत की अच्छी स्वच्छता।"
        },
        "prevention": {
            "en": [
                "Maintain scheduled drip fertigation with balanced micronutrients.",
                "Maintain yellow sticky traps to catch vector insects early."
            ],
            "mr": [
                "ठिबकद्वारे वेळेवर सूक्ष्म अन्नद्रव्ये आणि खते द्या.",
                "रसशोषक किडींवर लक्ष ठेवण्यासाठी पिवळे चिकट सापळे चालू ठेवा."
            ],
            "hi": [
                "टपक सिंचाई से संतुलित खाद और सूक्ष्म पोषक तत्व दें।",
                "कीटों की निगरानी के लिए पीले ट्रैप लगाए रखें।"
            ]
        },
        "management": {
            "en": ["No disease treatment needed. Maintain optimal staking, weeding, and water scheduling."],
            "mr": ["कोणत्याही उपचाराची गरज नाही. नियमित पाणी, आधार आणि निंदणी चालू ठेवा."],
            "hi": ["कोई उपचार आवश्यक नहीं है। सामान्य कृषि विधियां जारी रखें।"]
        },
        "is_healthy": True
    }
]

def build_knowledge_base():
    print(f"Total entries being written: {len(KNOWLEDGE_ENTRIES)}")
    assert len(KNOWLEDGE_ENTRIES) == 38, f"Expected 38 classes, got {len(KNOWLEDGE_ENTRIES)}"
    
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(KNOWLEDGE_ENTRIES, f, ensure_ascii=False, indent=2)
    print(f"Successfully generated {OUTPUT_FILE} with 38 full tri-lingual entries.")

if __name__ == "__main__":
    build_knowledge_base()
