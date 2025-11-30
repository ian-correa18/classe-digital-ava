import google.generativeai as genai

# A sua chave nova
CHAVE = 'AIzaSyCHI3uuZZm_TiAvjZ_O_HnLufzrR-DMqAo'

print(f"--- Iniciando Teste de Conexão ---")
print(f"Usando a chave: {CHAVE[:10]}...")

try:
    genai.configure(api_key=CHAVE)
    
    print("\nPerguntando ao Google quais modelos você pode usar...")
    modelos = list(genai.list_models())
    
    modelos_texto = []
    for m in modelos:
        # Filtra apenas modelos que geram texto
        if 'generateContent' in m.supported_generation_methods:
            modelos_texto.append(m.name)
            print(f"✅ Modelo Disponível: {m.name}")

    print("\n----------------RESUMO----------------")
    if not modelos_texto:
        print("❌ Nenhum modelo de texto encontrado. Verifique se a API 'Generative Language' está ativada.")
    else:
        print(f"🎉 Encontramos {len(modelos_texto)} modelos disponíveis!")
        print("Tente substituir no seu views.py por um destes nomes exatos.")

except Exception as e:
    print(f"\n❌ ERRO DE CONEXÃO: {e}")