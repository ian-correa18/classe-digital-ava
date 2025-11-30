import google.generativeai as genai
import os

# COLE SUA CHAVE AQUI DIRETAMENTE PARA TESTAR
API_KEY = 'AIzaSyCHI3uuZZm_TiAvjZ_O_HnLufzrR-DMqAo' 

genai.configure(api_key=API_KEY)

print("Listando modelos disponíveis...")
try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"Nome: {m.name}")
except Exception as e:
    print(f"Erro ao listar modelos: {e}")