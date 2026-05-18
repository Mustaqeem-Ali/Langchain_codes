from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="google/gemma-4-31B-it",
    task="text-generation"
)
model1 = ChatHuggingFace(llm=llm)
model2 = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
template1 = PromptTemplate(
    template="Create a short and simple notes from the following text\n {text}",
    input_variables=["text"]
)
template2 = PromptTemplate(
    template="create 5 questions using the following text: {text}",
    input_variables=["text"],
)
template3 = PromptTemplate(
    template="Merge the following notes and questions into a single document\n Notes:{notes}\n Questions:{questions}",
    input_variables=["notes","questions"]
)
str_parser = StrOutputParser()
parallel_chain = RunnableParallel(
    {
        "notes":template1 | model1 | str_parser,
        "questions":template2 | model2 | str_parser
    }
)
merger_chain = template3 | model1 | str_parser

chain = parallel_chain | merger_chain

response = chain.invoke({"text":"""This article is about the city in India. 
For other uses, see Hyderabad (disambiguation).
Hyderabad
Haidarābād
Metropolis

Skyline of Central Business District
The Charminar
Charminar
Birla Mandir
Birla Mandir

Telangana Secretariat
Buddha Statue
Buddha Statue at Hussain Sagar
Qutb Shahi tombs
Qutb Shahi tombs
Falaknuma Palace
Falaknuma Palace
Map
Wikimedia | © OpenStreetMap
Interactive map of Hyderabad
A map showing the location of Hyderabad in Telangana, India.A map showing the location 
of Hyderabad in Telangana, India.Hyderabad
Location in Hyderabad
Show map of Hyderabad
Show map of Telangana
Show map of India
Show map of Asia
Show map of Earth
Show all
Coordinates: 17°21′42″N 78°28′29″E
Country	India
State	Telangana
Districts	
Hyderabad
MedchalMalkajgiri
Ranga Reddy
Sangareddy
Founded	1591; 435 years ago
Founded by	Muhammad Qutb Shah
Named after	Ali
Government
 • Type	Municipal corporation
 • Body	CMC, GHMC and MMC
 • Mayor	Vacant (since 11 February 2026)
Area[1]
 • City
2,053 km2 (793 sq mi)
 • Metro	7,257 km2 (2,802 sq mi)
Elevation	536 m (1,759 ft)
Population (2011)[2]
 • City
6,809,970 (4th)
 • Estimate (2018)[3]
9,482,000
 • Density	10,477/km2 (27,140/sq mi)
 • Urban[4]	7,677,018 (6th)
 • Metro[5]	9.7 million (6th)
Demonym	Hyderabadi
Time zone	UTC+5:30 (IST)
PIN(s)	
500xxx, 501xxx, 502xxx
Area codes	+9140, 8413, 8414, 8415, 8417, 8418, 8453, 8455
Vehicle registration	TG-07 to TG-15
Official languages	
TeluguUrdu
International airport	Rajiv Gandhi International Airport (HYD)
Rapid transit	Hyderabad Metro
Website	www.ghmc.gov.in
Hyderabad[a] is the capital and largest city of the Indian state of Telangana. It occupies 
650 km2 (250 sq mi) on the Deccan Plateau along the banks of the Musi River, in the northern
part of South India.With an average altitude of 536 m (1,759 ft), much of Hyderabad is 
situated on hilly terrain around artificial lakes, including the Hussain Sagar lake, 
predating the city's founding, in the north of the city centre. According to the 2011 census of India,
Hyderabad is the fourth-most populous city in India with a population of 6.9 million 
residents within the city limits, and has a population of 9.7 million residents in the metropolitan
region, making it the sixth-most populous metropolitan area in India.

The Qutb Shahi dynasty's Muhammad Quli Qutb Shah established Hyderabad in 1591 to extend the capital 
beyond the fortified Golconda. In 1687, the city was annexed by the Mughals. In 1724, Asaf Jah I, the 
Mughal viceroy, declared his sovereignty and founded the Asaf Jahi dynasty, also known as the Nizams. 
Hyderabad served as the imperial capital of the Asaf Jahis from 1769 to 1948. As the capital of the 
princely state of Hyderabad, the city housed the British Residency and cantonment until Indian 
independence in 1947. Hyderabad was annexed by the Indian Union in 1948 and continued as a capital
 of Hyderabad State from 1948 to 1956. After the introduction of the States Reorganisation Act of 
1956, Hyderabad was made the capital of the newly formed Andhra Pradesh.In 2014, Andhra Pradesh was
split to form the state of Telangana, and Hyderabad became the joint capital of the two states until
2024.[6] Since 1956, the city has housed the Rashtrapati Nilayam, the winter office of the president 
                         of India.

Relics of the Qutb Shahi and Nizam eras remain visible today; the Charminar has come to symbolise the 
city. By the end of the early modern era, the Mughal Empire had declined in the Deccan, and the Nizam's 
patronage attracted men of letters from various parts of the world. A distinctive culture arose from the
amalgamation of local and migrated artisans, with painting, handicraft, jewellery, literature, dialect and 
clothing prominent even today. For its cuisine, the city is listed as a creative city of gastronomy by UNESCO. 
The Telugu film industry based in the city is the highest-grossing film industry in India as of 2021.

Until the 19th century, Hyderabad was known for its pearl industry and was nicknamed the "City of Pearls", 
and was the only trading centre for Golconda diamonds in the world. Many of the city's historical and 
traditional bazaars remain open. Hyderabad's central location between the Deccan Plateau and the Western Ghats,
 and industrialisation throughout the 20th century attracted major Indian research, manufacturing, educational and 
financial institutions. Since the 1990s, the city has emerged as an Indian hub of pharmaceuticals and biotechnology 
and information technology. The formation of the special economic zones of Hardware Park and HITEC City, dedicated 
to information technology, has encouraged leading multinationals to set up operations in Hyderabad.

"""})
print(response+"\n")

print(chain.get_graph().draw_ascii())



