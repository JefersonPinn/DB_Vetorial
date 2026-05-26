import tradutor
import vector_calc
import storage
import sys

def menu_adicionar():
    textos_input = []
    print("\n--- Adicionar Textos ---")
    print("Digite as frases. Quando terminar, digite 'voltar' para processar.")
    
    while True:
        entrada = input("> ").strip()
        if entrada.lower() == 'voltar':
            break
        if entrada: 
            textos_input.append(entrada)
            
    if textos_input:
        print("[Sistema] Atualizando matriz de coocorrência...")
        tradutor.processar_input(textos_input)
        
        tamanho_espaco = len(tradutor.vocabulario)
        vetor_semente = [1.0] * tamanho_espaco
        
        print("[Sistema] Calculando coordenadas via SVD...")
        coordenadas = vector_calc.calcular_embeddings_svd(tradutor.matriz, num_dimensoes=4)
        
        # O storage precisa receber a matriz para podermos comparar palavras depois
        storage.salvar_estado_json(tradutor.vocabulario, tradutor.id_em_palavra, tradutor.matriz, coordenadas)

def menu_comparar():
    # Precisamos carregar o estado atualizado do JSON para pegar as coordenadas
    estado = storage.carregar_estado_json()
    if not estado or not estado.get("coordenadas_vetoriais"):
        print("\n[Erro] Você precisa adicionar textos primeiro para gerar os vetores.")
        return

    coordenadas = estado["coordenadas_vetoriais"]

    print("\n--- Calcular Similaridade (Via SVD) ---")
    termo1 = input("Primeira palavra: ").strip().lower()
    termo2 = input("Segunda palavra: ").strip().lower()

    if termo1 not in tradutor.vocabulario or termo2 not in tradutor.vocabulario:
        print("\n[Erro] Uma ou ambas as palavras não existem no índice atual.")
        return

    id_1 = tradutor.vocabulario[termo1]
    id_2 = tradutor.vocabulario[termo2]

    # Extrai o vetor SVD 2D de cada palavra [x, y]
    vetor_1 = coordenadas[id_1]
    vetor_2 = coordenadas[id_2]

    print(f"\nCoord. '{termo1}': [{vetor_1[0]:.4f}, {vetor_1[1]:.4f}]")
    print(f"Coord. '{termo2}': [{vetor_2[0]:.4f}, {vetor_2[1]:.4f}]")

    score = vector_calc.similaridade_cosseno(vetor_1, vetor_2)
    print(f">> Similaridade SVD: {score:.4f}")  

# ==========================================
# FLUXO PRINCIPAL
# ==========================================
if __name__ == "__main__":
    print("Inicializando Motor")
    
    # Tenta carregar os dados existentes no disco ao iniciar
    estado = storage.carregar_estado_json()
    if estado:
        # Alimenta a memória RAM com os dados do disco
        tradutor.vocabulario = estado["vocabulario"]
        tradutor.id_em_palavra = {int(k): v for k, v in estado["id_em_palavra"].items()}
        tradutor.matriz = estado["matriz_coocorrencia"]
        print(f"Estado restaurado: {len(tradutor.vocabulario)} tokens na memória.")
    else:
        print("Nenhum estado anterior encontrado. Iniciando banco vazio.")

    # Laço infinito do programa
    while True:
        print("\n" + "="*35)
        print(" MENU PRINCIPAL ")
        print("="*35)
        print("[1] Adicionar ao Vocabulário")
        print("[2] Comparar Palavras")
        print("[3] Encerrar Sistema")
        
        escolha = input("\nSelecione uma operação: ").strip()
        
        if escolha == '1':
            menu_adicionar()
        elif escolha == '2':
            menu_comparar()
        elif escolha == '3':
            print("Encerrando operações no banco de dados.")
            sys.exit()
        else:
            print("Comando não reconhecido. Tente novamente.")