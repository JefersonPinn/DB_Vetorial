import json
import os

ARQUIVO_JSON = "banco_vetorial.json"

def salvar_estado_json(vocabulario, id_em_palavra, matriz, coordenadas):
    id_em_palavra_str = {str(k): v for k, v in id_em_palavra.items()}
    
    estado_banco = {
        "vocabulario": vocabulario,
        "id_em_palavra": id_em_palavra_str,
        "matriz_coocorrencia": matriz,
        "coordenadas_vetoriais": coordenadas
    }

    with open(ARQUIVO_JSON, 'w', encoding='utf-8') as f:
        json.dump(estado_banco, f, ensure_ascii=False, indent=4)
        
    print(f"\n[Persistência] Dados salvos com sucesso no arquivo: {ARQUIVO_JSON}")

def carregar_estado_json():
    if not os.path.exists(ARQUIVO_JSON):
        return None

    with open(ARQUIVO_JSON, 'r', encoding='utf-8') as f:
        estado_carregado = json.load(f)
        
    return estado_carregado