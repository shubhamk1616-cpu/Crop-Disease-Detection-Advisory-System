"""
Comprehensive Advisory Database Module for Crop Disease Detection System
Contains complete clinical, preventive, organic, chemical, and English/Hindi advisory
for PlantVillage & Kaggle 100K Labelled Dataset Crop Categories.
"""

DISEASE_ADVISORY = {
    # ---------------- CORN / MAIZE ----------------
    "Corn_(maize)___Common_rust_": {
        "disease_name": "Corn Common Rust",
        "crop": "Corn (Maize)",
        "scientific_name": "Puccinia sorghi",
        "severity": "Moderate to High",
        "symptoms": "Elongated powdery cinnamon-brown pustules on both upper and lower leaf surfaces of corn.",
        "organic_treatment": "Dust elemental sulfur (2g/L) or spray bio-agent Pseudomonas fluorescens (10g/L water).",
        "chemical_treatment": "Spray Propiconazole 25% EC (1ml/L) or Azoxystrobin 23% SC (1ml/L) at first rust sight.",
        "prevention": "Sow rust-resistant maize hybrids (HQPM cultivars); practice crop rotation with legumes.",
        "recommended_pesticides": ["Propiconazole 25% EC", "Azoxystrobin 23% SC", "Mancozeb 75% WP"],
        "translations": {
            "hi": {
                "disease_name": "मक्का का सामान्य रस्ट/गेरूई रोग (Common Rust)",
                "symptoms": "मक्का की पत्तियों के दोनों तरफ भूरे-दालचीनी रंग के पाउडर जैसे उभरे धब्बे।",
                "organic_treatment": "सल्फर पाउडर (2g/लीटर) या स्यूडोमोनास फ्लोरेसेंस (10g/लीटर) का छिड़काव करें।",
                "chemical_treatment": "प्रोपीकोनाज़ोल 25% EC (1ml/लीटर) या मैनकोजेब (2g/लीटर) का छिड़काव करें।",
                "prevention": "रोग-प्रतिरोधी मक्का किस्मों का उपयोग करें और फसल चक्र अपनाएं।"
            }
        }
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "disease_name": "Corn Northern Leaf Blight",
        "crop": "Corn (Maize)",
        "scientific_name": "Exserohilum turcicum",
        "severity": "High Risk",
        "symptoms": "Long elliptical grayish-green or tan lesions (cigar-shaped spots) on corn leaves.",
        "organic_treatment": "Spray Neem seed kernel extract (5%) and prune infected lower leaves.",
        "chemical_treatment": "Spray Mancozeb 75% WP (2.5g/L) or Tebuconazole 25.9% EC (1ml/L).",
        "prevention": "Incorporate crop residue deep into soil after harvest.",
        "recommended_pesticides": ["Mancozeb 75% WP", "Tebuconazole 25.9% EC"],
        "translations": {
            "hi": {
                "disease_name": "मक्का का उत्तरी पत्ती झुलसा रोग (Northern Leaf Blight)",
                "symptoms": "मक्का की पत्तियों पर लंबे सिगार के आकार के धूसर-भूरे धब्बे।",
                "organic_treatment": "नीम के बीज के अर्क (5%) का छिड़काव करें और नीचे की पत्तियों को हटाएं।",
                "chemical_treatment": "मैनकोजेब 75% WP (2.5g/लीटर) का छिड़काव करें।",
                "prevention": "कटाई के बाद फसल अवशेषों को मिट्टी में अच्छी तरह दबाएं।"
            }
        }
    },
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "disease_name": "Corn Gray Leaf Spot",
        "crop": "Corn (Maize)",
        "scientific_name": "Cercospora zeae-maydis",
        "severity": "Moderate",
        "symptoms": "Rectangular brown-gray lesions restricted by leaf veins on corn foliage.",
        "organic_treatment": "Apply Trichoderma harzianum bio-fungicide (5g/L).",
        "chemical_treatment": "Spray Pyraclostrobin 20% WG (1g/L water).",
        "prevention": "Maintain wide plant spacing for canopy air flow.",
        "recommended_pesticides": ["Pyraclostrobin", "Azoxystrobin"],
        "translations": {
            "hi": {
                "disease_name": "मक्का का ग्रे लीफ स्पॉट (Gray Leaf Spot)",
                "symptoms": "पत्तियों की नसों के बीच आयताकार भूरे-सफेद धब्बे।",
                "organic_treatment": "ट्राइकोडर्मा (5g/लीटर) का छिड़काव करें।",
                "chemical_treatment": "पाइराक्लोस्ट्रोबिन (1g/लीटर) का छिड़काव करें।",
                "prevention": "पौधों के बीच उचित दूरी बनाकर रखें।"
            }
        }
    },
    "Corn_(maize)___healthy": {
        "disease_name": "Healthy Corn Leaf",
        "crop": "Corn (Maize)",
        "scientific_name": "Zea mays",
        "severity": "Healthy",
        "symptoms": "Broad dark green parallel leaves, sturdy stalk, free of lesions or rust spots.",
        "organic_treatment": "Apply Vermicompost (2 tons/acre) and balanced bio-fertilizers.",
        "chemical_treatment": "No chemical treatment required.",
        "prevention": "Ensure timely irrigation and weed control.",
        "recommended_pesticides": ["None (Organic fertilizers only)"],
        "translations": {
            "hi": {
                "disease_name": "स्वस्थ मक्का का पौधा (Healthy)",
                "symptoms": "पत्तियां चौड़ी, गहरी हरी और पूरी तरह स्वस्थ हैं।",
                "organic_treatment": "वर्मीकंपोस्ट और संतुलित जैविक खाद दें।",
                "chemical_treatment": "किसी रसायन की आवश्यकता नहीं है।",
                "prevention": "समय पर सिंचाई और खरपतवार नियंत्रण रखें।"
            }
        }
    },

    # ---------------- TOMATO ----------------
    "Tomato___Early_blight": {
        "disease_name": "Tomato Early Blight",
        "crop": "Tomato",
        "scientific_name": "Alternaria solani",
        "severity": "Moderate to High",
        "symptoms": "Concentric dark rings ('target board' pattern) on older tomato leaves.",
        "organic_treatment": "Apply Neem oil extract (5ml/L) or Copper Oxychloride spray.",
        "chemical_treatment": "Spray Mancozeb 75% WP (2g/L) or Chlorothalonil 75% WP (2g/L).",
        "prevention": "Rotate crops every 2-3 years; use drip irrigation.",
        "recommended_pesticides": ["Mancozeb 75% WP", "Chlorothalonil"],
        "translations": {
            "hi": {
                "disease_name": "टमाटर का अगेती झुलसा रोग (Early Blight)",
                "symptoms": "पुराने पत्तों पर गोल काले छल्ले (टारगेट पैटर्न) और पत्तों का पीला पड़ना।",
                "organic_treatment": "नीम तेल (5ml/लीटर) का छिड़काव करें। संक्रमित नीचे की पत्तियों को तोड़कर नष्ट करें।",
                "chemical_treatment": "मैनकोजेब 75% WP (2 ग्राम/लीटर पानी) का छिड़काव 10 दिनों के अंतराल पर करें।",
                "prevention": "फसल चक्र अपनाएं। ड्रिप सिंचाई का उपयोग करें।"
            }
        }
    },
    "Tomato___Late_blight": {
        "disease_name": "Tomato Late Blight",
        "crop": "Tomato",
        "scientific_name": "Phytophthora infestans",
        "severity": "Critical",
        "symptoms": "Large, dark water-soaked leaf spots, white fungal growth under leaves.",
        "organic_treatment": "Spray Trichoderma viride bio-fungicide (5g/L) and remove infected leaves.",
        "chemical_treatment": "Apply Metalaxyl 8% + Mancozeb 64% WP (2.5g/L water).",
        "prevention": "Avoid overhead sprinkler irrigation.",
        "recommended_pesticides": ["Ridomil Gold", "Copper Hydroxide"],
        "translations": {
            "hi": {
                "disease_name": "टमाटर का पछेती झुलसा रोग (Late Blight)",
                "symptoms": "पत्तियों पर बड़े काले/भूरे धब्बे, पत्ती की निचली सतह पर सफेद फफूंद।",
                "organic_treatment": "ट्राइकोडर्मा विरिडी (5g/लीटर) का छिड़काव करें। संक्रमित पौधों को नष्ट करें।",
                "chemical_treatment": "रीडोमिल गोल्ड (2.5g/लीटर) का तुरंत छिड़काव करें।",
                "prevention": "ऊपर से पानी देने से बचें। उचित दूरी रखें।"
            }
        }
    },
    "Tomato___healthy": {
        "disease_name": "Healthy Tomato Leaf",
        "crop": "Tomato",
        "scientific_name": "Solanum lycopersicum",
        "severity": "Healthy",
        "symptoms": "Vibrant green leaves, firm texture, clean venation.",
        "organic_treatment": "Maintain organic composting (Vermicompost 2kg/plant).",
        "chemical_treatment": "No chemical treatment required.",
        "prevention": "Continue good cultural practices: mulching and pruning.",
        "recommended_pesticides": ["None"],
        "translations": {
            "hi": {
                "disease_name": "स्वस्थ टमाटर की पत्ती (Healthy)",
                "symptoms": "पत्तियां पूरी तरह हरी, चमकदार और निरोग हैं।",
                "organic_treatment": "वर्मीकंपोस्ट (2 किग्रा/पौधा) दें और नियमित सिंचाई करें।",
                "chemical_treatment": "किसी रसायन की आवश्यकता नहीं है।",
                "prevention": "मल्चिंग और नियमित कटाई-छंटाई जारी रखें।"
            }
        }
    },

    # ---------------- POTATO ----------------
    "Potato___Early_blight": {
        "disease_name": "Potato Early Blight",
        "crop": "Potato",
        "scientific_name": "Alternaria solani",
        "severity": "Moderate",
        "symptoms": "Small brown-black spots with target-like concentric rings on potato foliage.",
        "organic_treatment": "Bordeaux mixture spray (1%) or Bacillus subtilis application.",
        "chemical_treatment": "Mancozeb 75% WP @ 2g/L or Propineb 70% WP @ 2g/L.",
        "prevention": "Ensure adequate nitrogen soil balance; deep plowing after harvest.",
        "recommended_pesticides": ["Mancozeb", "Propineb"],
        "translations": {
            "hi": {
                "disease_name": "आलू का अगेती झुलसा रोग (Early Blight)",
                "symptoms": "निचली पत्तियों पर गोल भूरे धब्बे और छल्ले।",
                "organic_treatment": "बोर्डो मिश्रण (1%) का छिड़काव करें।",
                "chemical_treatment": "मैनकोजेब 75% WP (2g/लीटर) का छिड़काव करें।",
                "prevention": "नाइट्रोजन का संतुलित उपयोग करें और गहरी जुताई करें।"
            }
        }
    },
    "Potato___Late_blight": {
        "disease_name": "Potato Late Blight",
        "crop": "Potato",
        "scientific_name": "Phytophthora infestans",
        "severity": "Critical",
        "symptoms": "Water-soaked dark lesions on leaf tips, rotting tubers.",
        "organic_treatment": "Apply Copper sulfate + hydrated lime spray.",
        "chemical_treatment": "Spray Cymoxanil 8% + Mancozeb 64% WP (3g/L).",
        "prevention": "Use certified disease-free seed tubers.",
        "recommended_pesticides": ["Cymoxanil + Mancozeb", "Metalaxyl"],
        "translations": {
            "hi": {
                "disease_name": "आलू का पछेती झुलसा रोग (Late Blight)",
                "symptoms": "पत्तियों की नोक पर काले गीले धब्बे, तना गलना और आलू सड़ना।",
                "organic_treatment": "कॉपर सल्फेट स्प्रे का उपयोग करें।",
                "chemical_treatment": "साइमोक्सानिल + मैनकोजेब (3g/लीटर) का छिड़काव करें।",
                "prevention": "प्रमाणित रोगमुक्त बीजों का ही उपयोग करें।"
            }
        }
    },
    "Potato___healthy": {
        "disease_name": "Healthy Potato Foliage",
        "crop": "Potato",
        "scientific_name": "Solanum tuberosum",
        "severity": "Healthy",
        "symptoms": "Dark green sturdy potato foliage without patches or curling.",
        "organic_treatment": "Regular earthing up, apply composted manure.",
        "chemical_treatment": "None required.",
        "prevention": "Keep field free of weeds.",
        "recommended_pesticides": ["None"],
        "translations": {
            "hi": {
                "disease_name": "स्वस्थ आलू का पौधा (Healthy)",
                "symptoms": "पौधा पूरी तरह स्वस्थ और हरा-भरा है।",
                "organic_treatment": "गोबर की खाद का प्रयोग करें।",
                "chemical_treatment": "कोई रसायन आवश्यक नहीं।",
                "prevention": "खरपतवार नियंत्रण रखें।"
            }
        }
    },

    # ---------------- APPLE ----------------
    "Apple___Apple_scab": {
        "disease_name": "Apple Scab",
        "crop": "Apple",
        "scientific_name": "Venturia inaequalis",
        "severity": "Moderate to High",
        "symptoms": "Olive-green to dark brown velvet-like spots on apple leaves.",
        "organic_treatment": "Spray sulfur WP or lime sulfur mixture.",
        "chemical_treatment": "Apply Difenoconazole 25% EC (0.5ml/L) or Captan 50% WP (2.5g/L).",
        "prevention": "Plant scab-resistant cultivars; prune canopy.",
        "recommended_pesticides": ["Difenoconazole", "Captan"],
        "translations": {
            "hi": {
                "disease_name": "सेब का स्कैब रोग (Apple Scab)",
                "symptoms": "पत्तियों और फलों पर जैतून-हरे से काले खुरदरे धब्बे।",
                "organic_treatment": "सल्फर पाउडर का छिड़काव करें।",
                "chemical_treatment": "डिफेनोकोनाज़ोल 25% EC (0.5ml/लीटर) का छिड़काव करें।",
                "prevention": "प्रतिरोधी किस्मों का चयन करें।"
            }
        }
    },
    "Apple___Black_rot": {
        "disease_name": "Apple Black Rot",
        "crop": "Apple",
        "scientific_name": "Botryosphaeria obtusa",
        "severity": "High",
        "symptoms": "Purple leaf spots enlarging into frog-eye circles with brown centers.",
        "organic_treatment": "Prune out dead wood and mummified fruits.",
        "chemical_treatment": "Spray Thiophanate-Methyl 70% WP (1g/L).",
        "prevention": "Keep trees stress-free with adequate drip watering.",
        "recommended_pesticides": ["Thiophanate-Methyl", "Zineb"],
        "translations": {
            "hi": {
                "disease_name": "सेब का ब्लैक रॉट (Black Rot)",
                "symptoms": "पत्तियों पर बैंगनी और भूरे गोल धब्बे ('मेढक की आंख' जैसे)।",
                "organic_treatment": "सूखी और संक्रमित टहनियों को काट कर हटा दें।",
                "chemical_treatment": "थियोफिनेट-मिथाइल (1g/लीटर) का स्प्रे करें।",
                "prevention": "पौधों को उचित सिंचाई दें।"
            }
        }
    },
    "Apple___healthy": {
        "disease_name": "Healthy Apple Leaf",
        "crop": "Apple",
        "scientific_name": "Malus domestica",
        "severity": "Healthy",
        "symptoms": "Clean, dark green leaf structure free of spots.",
        "organic_treatment": "Annual pruning, compost application.",
        "chemical_treatment": "None required.",
        "prevention": "Routine orchard hygiene.",
        "recommended_pesticides": ["None"],
        "translations": {
            "hi": {
                "disease_name": "स्वस्थ सेब की पत्ती (Healthy)",
                "symptoms": "पत्ती पूरी तरह स्वस्थ और हरी है।",
                "organic_treatment": "वार्षिक छंटाई और जैविक खाद दें।",
                "chemical_treatment": "कोई रसायन नहीं।",
                "prevention": "बाग की सफाई रखें।"
            }
        }
    },

    # ---------------- GRAPE ----------------
    "Grape___Black_rot": {
        "disease_name": "Grape Black Rot",
        "crop": "Grape",
        "scientific_name": "Guignardia bidwellii",
        "severity": "High",
        "symptoms": "Reddish-brown circular spots on grape leaves with black specks.",
        "organic_treatment": "Prune mummified clusters; spray copper oxychloride.",
        "chemical_treatment": "Spray Myclobutanil 10% WP (0.4g/L) or Tebuconazole (1ml/L).",
        "prevention": "Maintain vine canopy openness for sun penetration.",
        "recommended_pesticides": ["Myclobutanil", "Tebuconazole"],
        "translations": {
            "hi": {
                "disease_name": "अंगूर का ब्लैक रॉट (Black Rot)",
                "symptoms": "पत्तियों पर लाल-भूरे धब्बे और अंगूर के गुच्छों का सूख कर काला पड़ना।",
                "organic_treatment": "सूखे गुच्छों को काटें और कॉपर ऑक्सीक्लोराइड छिड़कें।",
                "chemical_treatment": "मायक्लोबुटानिल (1ml/लीटर) का छिड़काव करें।",
                "prevention": "हवा और धूप का आवागमन सुनिश्चित करें।"
            }
        }
    },
    "Grape___healthy": {
        "disease_name": "Healthy Grape Leaf",
        "crop": "Grape",
        "scientific_name": "Vitis vinifera",
        "severity": "Healthy",
        "symptoms": "Lush green lobed leaves without brown lesions.",
        "organic_treatment": "Drip irrigation, canopy training.",
        "chemical_treatment": "None required.",
        "prevention": "Routine trellis management.",
        "recommended_pesticides": ["None"],
        "translations": {
            "hi": {
                "disease_name": "स्वस्थ अंगूर की पत्ती (Healthy)",
                "symptoms": "पत्तियां हरी और बेदाग हैं।",
                "organic_treatment": "उचित सिंचाई दें।",
                "chemical_treatment": "कोई रसायन नहीं।",
                "prevention": "लता प्रबंध पर ध्यान दें।"
            }
        }
    },

    # ---------------- PEPPER BELL ----------------
    "Pepper,_bell___Bacterial_spot": {
        "disease_name": "Pepper Bell Bacterial Spot",
        "crop": "Bell Pepper / Shimla Mirch",
        "scientific_name": "Xanthomonas euvesicatoria",
        "severity": "Moderate to High",
        "symptoms": "Small yellow-green spots on leaves turning dark brown with yellow halos.",
        "organic_treatment": "Spray copper hydroxide solution.",
        "chemical_treatment": "Copper Oxychloride 50% WP (2.5g/L) + Streptocycline (6g/60L).",
        "prevention": "Avoid handling plants when wet.",
        "recommended_pesticides": ["Copper Oxychloride", "Streptocycline"],
        "translations": {
            "hi": {
                "disease_name": "शिमला मिर्च का जीवाणु धब्बा रोग (Bacterial Spot)",
                "symptoms": "पत्तियों पर पीले-हरे छोटे धब्बे जो बाद में भूरे हो जाते हैं।",
                "organic_treatment": "कॉपर हाइड्रॉक्साइड का छिड़काव करें।",
                "chemical_treatment": "कॉपर ऑक्सीक्लोराइड + स्ट्रैप्टोसाइक्लिन का छिड़काव करें।",
                "prevention": "गीले पौधों को छूने से बचें।"
            }
        }
    },
    "Pepper,_bell___healthy": {
        "disease_name": "Healthy Bell Pepper Leaf",
        "crop": "Bell Pepper / Shimla Mirch",
        "scientific_name": "Capsicum annuum",
        "severity": "Healthy",
        "symptoms": "Vibrant green smooth leaves, free of spots.",
        "organic_treatment": "Neem cake soil application.",
        "chemical_treatment": "None required.",
        "prevention": "Maintain soil moisture.",
        "recommended_pesticides": ["None"],
        "translations": {
            "hi": {
                "disease_name": "स्वस्थ शिमला मिर्च का पौधा (Healthy)",
                "symptoms": "पत्तियां हरी और बेदाग हैं।",
                "organic_treatment": "नीम की खली का प्रयोग करें।",
                "chemical_treatment": "कोई रसायन नहीं।",
                "prevention": "मृदा नमी बनाए रखें।"
            }
        }
    }
}

DEFAULT_ADVISORY = {
    "disease_name": "General Leaf Infection Detected",
    "crop": "General Crop",
    "scientific_name": "Pathogen Agent",
    "severity": "Moderate",
    "symptoms": "Unusual spotting or leaf discoloration observed on plant tissue.",
    "organic_treatment": "Isolate infected leaves. Apply Neem oil spray (5ml/L).",
    "chemical_treatment": "Broad-spectrum fungicide spray (Mancozeb 75% WP @ 2g/L).",
    "prevention": "Ensure good ventilation, sunlight, and drip irrigation.",
    "recommended_pesticides": ["Mancozeb 75% WP", "Neem Oil Extract"],
    "translations": {
        "hi": {
            "disease_name": "सामान्य पत्ती का संक्रमण",
            "symptoms": "पत्ती पर असमान धब्बे या रंग में बदलाव।",
            "organic_treatment": "संक्रमित पत्तियों को हटाएं। नीम का तेल (5ml/लीटर) छिड़कें।",
            "chemical_treatment": "मैनकोजेब 75% WP (2g/लीटर) का स्प्रे करें।",
            "prevention": "पौधों में पर्याप्त धूप और हवा सुनिश्चित करें।"
        }
    }
}

def get_advisory_data(label_key: str, lang: str = "en") -> dict:
    """Retrieve advisory information in English or Hindi."""
    data = DISEASE_ADVISORY.get(label_key, DEFAULT_ADVISORY).copy()
    
    if lang == "hi" and "translations" in data and "hi" in data["translations"]:
        trans = data["translations"]["hi"]
        for k, v in trans.items():
            data[k] = v
            
    return data
