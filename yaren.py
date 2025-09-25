



# # region Test
# #rom agents import Agent, InputGuardrail, GuardrailFunctionOutput, Runner
# #rom pydantic import BaseModel
# #mport os
# #mport openai
# #
# # OpenAI API anahtarını ortam değişkeninden al
# #penai.api_key = os.getenv("OPENAI_API_KEY")
# #
# #
# #lass HomeworkOutput(BaseModel):
# #   is_homework: bool
# #   reasoning: str
# #   
# #
# #
# # Guardrail agent
# #uardrail_agent = Agent(
# #   name="Guardrail check",
# #   instructions="Check if the user is asking about homework.",
# #   output_type=HomeworkOutput,
# #
# #
# # Math agent
# #ath_tutor_agent = Agent(
# #   name="Math Tutor",
# #   handoff_description="Specialist agent for math questions",
# #   instructions="You provide help with math problems. Explain your reasoning at each step and include examples",
# #
# #
# # History agent
# #istory_tutor_agent = Agent(
# #   name="History Tutor",
# #   handoff_description="Specialist agent for historical questions",
# #   instructions="You provide assistance with historical queries. Explain important events and context clearly.",
# #
# #
# #
# # Guardrail function
# #ef homework_guardrail(ctx, agent, input_data):
# #   result = Runner.run(guardrail_agent, input_data, context=ctx.context)
# #   final_output = result.final_output_as(HomeworkOutput)
# #   return GuardrailFunctionOutput(
# #       output_info=final_output,
# #       tripwire_triggered=not final_output.is_homework,
# #   )
# #
# #
# # Triage agent
# #riage_agent = Agent(
# #   name="Triage Agent",
# #   instructions="You determine which agent to use based on the user's homework question",
# #   handoffs=[history_tutor_agent, math_tutor_agent],
# #   input_guardrails=[
# #       InputGuardrail(guardrail_function=homework_guardrail),
# #   ],
# #
# #
# #
# #
# #mport asyncio
# #
# #sync def main():
# #   runner = Runner()
# #   result = await runner.run()   # ✅ await ile çağır
# #   print("Sonuç 1:", result.final_output)
# #
# #f __name__ == "__main__":
# #   asyncio.run(main())
# #

# # endregion
# #from agents import Agent, Runner,InputGuardrail, GuardrailFunctionOutput
# #from pydantic import BaseModel
# #import asyncio
# #import openai
# #
# #
# #class Good_OrBed(BaseModel):
# #    reasoning: str
# #    has_rank: bool
# #
# #prompt = f"""
# #Sen çok yarımsever bir asistan  kullanıcıların sorduğu sorulara uygun cevap üretirsin
# #    Eğer kullanıcı üniveriste puan sırmalsını 200 bin ve üsütnde bir sayı söylerse başarı sırasının kötü olduğunu 100-150 bin arasında ise
# #    müğhendislik fakültesi kazanbilir 100 bin altında ise tıp fakültesine gidebilrisn de
# #    Her zamna nazik ve kibar ol ingilzce konuşursa ingilzce , türkçe konuşursa türkçe cevap ve bu dilller dışında asla cevap üretme
# #
# #
# #"""
# #agent = Agent(
# #    name = "Asistan test",
# #    instructions = "Kullanıcının mesajında başarı sırası (örn. 50 bin, 200 bin gibi) olup olmadığını tespit et.",
# #    output_type = Good_OrBed)
# #
# #nain_agent = Agent(
# #    name = "Ana yürütücü",
# #    instructions = prompt
# #    
# #)
# #async def siralama_guardrail(ctx, agent, input_data):
# #    result = await Runner.run(agent, input_data, context=ctx.context)
# #    final_output = result.final_output_as(Good_OrBed)
# #    return GuardrailFunctionOutput(
# #        output_info=final_output,
# #        tripwire_triggered=not final_output.has_rank,
# #    )
# #
# #
# ## Triage agent (hem guardrail hem asıl agent birlikte)
# #triage_agent = Agent(
# #    name="Triage Agent",
# #    instructions="Kullanıcı mesajına göre başarı sırası varsa devam et, yoksa reddet.",
# #    handoffs=[nain_agent],
# #    input_guardrails=[
# #        InputGuardrail(guardrail_function=siralama_guardrail),
# #    ],
# #)
# #
# #
# #
# #async def main():
# #    result = await Runner.run(triage_agent, "Üniversite sıralama 50 bin geldi bu sonuçlar sence naısl tıp fakültesinie gidebilri miyim.")
# #    print(f"sonuçlar: {result.final_output}")
# #
# #
# #if __name__ == "__main__":
# #    asyncio.run(main())


# from pydantic import BaseModel
# import asyncio
# from gpt4all import GPT4All

# # Çıktı modeli
# class Good_OrBed(BaseModel):
#     reasoning: str
#     has_rank: bool

# # Prompt
# main_prompt = """
# Sen yardımsever bir asistan olarak sadece kısa ve net cevap verirsin.
# Kullanıcının verdiği üniversite puan sıralamasına göre:
# - 200.000 ve üstü → başarı kötü
# - 100.000–150.000 → mühendislik fakültesi
# - 100.000 altı → tıp fakültesi
# Sadece ilgili fakülteyi ve kısa bir yorum ver. 
# Her zaman nazik ol.
# """

# # Model yolu (senin verdiğin yol)
# model_path = "/Users/yarenberenozturk/Desktop/agent/mistral-7b-instruct-v0.2.Q4_K_S.gguf"

# print("GPT4All modeli yükleniyor, biraz sürebilir...")
# model = GPT4All(model_path)

# # Agent fonksiyonu
# async def run_agent(input_text: str):
#     full_input = main_prompt + f"\n\nKullanıcı: {input_text}\nAsistan:"
#     # Modeli direkt çağırıp cevap alıyoruz
#     reply = model.generate(full_input, max_tokens=200)  # temperature kaldırıldı
#     has_rank = any(char.isdigit() for char in input_text)
#     return Good_OrBed(reasoning=reply.strip(), has_rank=has_rank)

# # Main
# async def main():
#     user_input = "Üniversite sıralama 120 bin geldi, bu sonuçlarla hangi fakülteye gidebilirim?"
#     result = await run_agent(user_input)

#     if result.has_rank:
#         print("Sonuç:", result.reasoning)
#     else:
#         print("Uyarı: Mesajda başarı sırası tespit edilemedi!")

# if __name__ == "__main__":
#     asyncio.run(main())

# Load model directly

#import os
#from dotenv import load_dotenv
 #from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
#import torch
#from config import HF_TOKEN

# .env dosyasını yükle
#load_dotenv()

# Hugging Face token al
#hf_token = os.getenv("HF_TOKEN")

# Model ID
#model_id = "meta-llama/Meta-Llama-3-8B-Instruct"

# Tokenizer ve model yükle
#tokenizer = AutoTokenizer.from_pretrained(model_id, token=hf_token)

#model = AutoModelForCausalLM.from_pretrained(
 #   model_id,
  #  torch_dtype=torch.float16,   # sadece F16 olsun
   # device_map="auto",
    #token=hf_token
#)

# Pipeline oluştur
#pipe = pipeline(
 #   "text-generation",
  #  model=model,
   # tokenizer=tokenizer
#)

# Basit bir soru-cevap döngüsü
#while True:
    #question = input("🟢 Soru: ")
   # if question.lower() in ["exit", "quit", "çık", "q"]:
       # print("Çıkılıyor...")
       # break

    #output = pipe(
       # question,
        #max_new_tokens=256,
       # do_sample=True,
       # temperature=0.7,
       # top_p=0.9
   # )

    #print("🤖 Cevap:", output[0]["generated_text"])






from pydantic import BaseModel
import re

# Çıktı modeli
class Good_OrBed(BaseModel):
    reasoning: str
    has_rank: bool

# Üniversite sıralamasına göre kısa yorum fonksiyonu
def fakulte_sonuc(sira: int) -> Good_OrBed:
    if sira >= 200_000:
        yorum = "Başarı kötü, dikkatli ol."
    elif 100_000 <= sira <= 150_000:
        yorum = "Mühendislik fakültesi uygun."
    else:
        yorum = "Tıp fakültesi uygun."
    
    return Good_OrBed(reasoning=yorum, has_rank=True)

# Basit doğal dil işleme: input’tan sayı çek
def extract_number(text: str) -> int | None:
    # Nokta/virgül temizleme, sadece sayı al
    numbers = re.findall(r'\d{1,7}', text.replace(".", "").replace(",", ""))
    if numbers:
        return int(numbers[0])
    return None

# Interaktif chat
if __name__ == "__main__":
    print("🟢 Üniversite Koçu Chat (Çıkmak için 'exit' yazın)")
    while True:
        user_input = input("📝 Soru veya sıralaman nedir? ")
        if user_input.lower() in ["exit", "quit", "çık"]:
            print("Çıkılıyor...")
            break
        
        sira = extract_number(user_input)
        if sira is not None:
            sonuc = fakulte_sonuc(sira)
            print(f"✅ Sonuç: {sonuc.reasoning}\n")
        else:
            print("⚠️ Sıralamayı bulamadım, lütfen rakam ile belirtin.\n")
