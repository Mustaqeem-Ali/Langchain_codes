from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

    

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

Review = {
    "title" : "Review",
    "type" : "object",
    "properties" : {
        "rating" : {
            "type" : "integer",
            "description" : "Rating out of 5",
            "minimum" : 0,
            "maximum" : 5
        },
        "summary" : {
            "type" : "string",
            "description" : "A brief summary of the review"
        },
        "sentiment" : {
            "type" : "string",
            "description" : "The sentiment of the review (positive, negative, neutral)",
            "enum" : ["pos", "neg", "neu"]
        },
        "pros" : {
            "type" : ["array","null"],
            "description" : "A list of pros mentioned in the review",
            "items" : {
                "type" : "string"
            }
        },
        "cons" : {
            "type" : ["array","null"],
            "description" : "A list of cons mentioned in the review",
            "items" : {
                "type" : "string"
            }
        },
        "key_themes" : {
            "type" : "array",
            "description" : "Key themes or topics discussed in the review",
            "items" : {
                "type" : "string"
            }
        },
        "name":{
            "type" : ["string","null"],
            "description" : "Name of the reviewer"
        },
        "email":{
            "type":["string","null"],
            "description":"Email of the reviewer",
            "format":"email"
        }
    },
    "required" : ["rating", "summary", "sentiment", "key_themes"]
}

structureOutput = model.with_structured_output(Review)

import time
start_time = time.time()
response = structureOutput.invoke(""" The Realme P3 Ultra is a 
performance-focused mid-range smartphone launched in March 2025. 
It positions itself as a "segment redefiner" by offering flagship-level power, 
a premium curved display, and robust durability (IP69 rating) at a 
competitive price point, typically starting around ₹24,999 to ₹26,999.
Overall Rating: 4.2 / 5Design & Build: 8.5/10Display: 9.0
10Performance: 9.5/10Camera: 7.5/10Battery & Charging: 8.5/10
ProsClass-Leading Performance: Powered by the MediaTek Dimensity 8350 Ultra, 
it handles heavy multitasking and gaming (like BGMI at 90fps) with ease.
Stunning Display: The 6.83-inch 1.5K Quad-Curved AMOLED panel is vibrant 
and supports a 120Hz refresh rate with 1500 nits peak brightness.Top-Tier 
Durability: It features a rare triple IP rating (IP66/IP68/IP69), making 
it resistant to high-pressure water jets and full submersion.Massive 
Battery: The 6,000mAh Titan battery provides exceptional endurance, 
often lasting over 1.5 days on mixed use.Fast Charging: Supports 80W SuperVOOC 
charging, which can fuel the phone from 1% to 100 in roughly 45-50 minutes.
ConsAverage Cameras: While the 50MP main sensor is solid in daylight, 
low-light performance is inconsistent, and skin tones often appear 
oversaturated or unnatural.Bloatware: The Realme UI 6 comes with several 
pre-installed "Hot Apps" and "Hot Games" that require manual cleanup.
Slippery Design: The slim, curved design and glossy finishes can make the 
phone difficult to grip without the included protective case.No Storage 
Expansion: Lacks a microSD card slot, which might be a dealbreaker for heavy media users.
Review by john doe and for contacting me contact me at hello@gmail.com""")

end_time = time.time()

print(response)

print(f"\n time taken for response : {end_time - start_time} seconds")
