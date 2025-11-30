import google.generativeai as genai
import os

# Cole a sua chave AQUI (a mesma que está no settings.py)
CHAVE_API = 'AIzaSyCHI3uuZZm_TiAvjZ_O_HnLufzrR-DMqAo'

print(f"--- Testando Credenciais ---")
genai.configure(api_key=CHAVE_API)

try:
    print("Perguntando ao Google quais modelos estão disponíveis para você...")
    modelos = list(genai.list_models())
    
    encontrou = False
    print("\n=== MODELOS DE TEXTO DISPONÍVEIS ===")
    for m in modelos:
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ NOME EXATO: {m.name}")
            encontrou = True
            
    if not encontrou:
        print("❌ Nenhum modelo encontrado. A API pode não estar ativa na sua conta.")
    else:
        print("\nCOPIE UM DOS NOMES ACIMA (sem o 'models/') e coloque no seu views.py")

except Exception as e:
    print(f"\n❌ ERRO GRAVE: {e}")