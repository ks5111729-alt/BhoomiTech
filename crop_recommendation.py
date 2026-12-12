
def recommend_crop(nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall):

    # Crop recommendation rules
    if nitrogen > 80 and phosphorus > 35 and potassium > 35:
        return {
            "crop": "Rice (धान)",
            "reason": "मिट्टी में नाइट्रोजन और अन्य पोषक तत्व अच्छे स्तर पर हैं।"
        }

    elif nitrogen < 50 and phosphorus > 40 and potassium > 40:
        return {
            "crop": "Chickpea (चना)",
            "reason": "कम नाइट्रोजन और पर्याप्त फॉस्फोरस-पोटैशियम चने के लिए अनुकूल हो सकते हैं।"
        }

    elif temperature > 25 and humidity > 60 and rainfall > 100:
        return {
            "crop": "Cotton (कपास)",
            "reason": "तापमान, नमी और वर्षा कपास के लिए अनुकूल हो सकते हैं।"
        }

    elif ph >= 6 and ph <= 7.5 and rainfall > 50:
        return {
            "crop": "Maize (मक्का)",
            "reason": "मिट्टी का pH और वर्षा मक्का के लिए अनुकूल हो सकते हैं।"
        }

    else:
        return {
            "crop": "मिट्टी की जाँच आवश्यक",
            "reason": "इन परिस्थितियों में विश्वसनीय फसल सुझाव के लिए अधिक जानकारी चाहिए।"
        }
