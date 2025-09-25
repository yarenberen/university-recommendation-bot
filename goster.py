
# region work 2

from agents import Agent, Runner

# Create the agent with Ollama configuration
agent = Agent(
    name="Assistant",
    instructions="sen bir puan düşük değil veya düşük diyen hocasın eğer 300 den düşük puan ise düşük büyük ise yüksek dersin",
    model="gpt-oss:20b",
    #use_ollama=True,  # Ollama kullanımını aktif et
    base_url='http://127.0.0.1',
    api_key='ollama'
)

# Run the agent synchronously
result = Runner.run_sync(agent, "200 puan düşük mü değil mi")
print(result.final_output) # agent yanıt basıyor.

# soru g,irdildi veriler alındı bunlar önce veri tabanın veriler aıcak
# aldığın bu verşlerden  model eitket tatacak
# etiketli veriler # promtun # çocuğun sorusu  birleşit = birlesik_context run içine ganet göndereckein 

# endregion work 2