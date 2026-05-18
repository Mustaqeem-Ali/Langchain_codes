import json
json_ob = {
    "title": "Artificial Intelligence",
    "summary": "Artificial Intelligence (AI) refers to the simulation of human intelligence in machines that are programmed to think and learn like humans. It encompasses a wide range of technologies and applications, including machine learning, natural language processing, computer vision, and robotics. AI systems can analyze large amounts of data, recognize patterns, and make decisions based on that data. The goal of AI is to create systems that can perform tasks that typically require human intelligence, such as understanding language, recognizing images, and making predictions."
}
print(json.dumps(json_ob, indent=4))