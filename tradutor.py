vocabulario = {}
id_em_palavra = {}
matriz = []
tamanho_vizinhança = 2

def tokenizar(texto: str):
    return texto.lower().split()

def alimentar_vocabulario(input):  
    global matriz 
    indice_atual = 0
    for palavras in input:
        tokens = tokenizar(palavras)
        for token in tokens:
            if token not in vocabulario:
                vocabulario[token] = indice_atual
                id_em_palavra[indice_atual] = token
                indice_atual += 1
        
    tamanho_vocabulario = len(vocabulario)
    matriz = [[0]* tamanho_vocabulario for _ in range(tamanho_vocabulario)]

def processar_input(input: str):
    alimentar_vocabulario(input)
    for texto in input:
        tokens = tokenizar(texto)
        tamanho_texto = len(tokens)

        for i, token_analisado in enumerate(tokens):
            id_analisado = vocabulario[token_analisado]
            inicio_analise = max(0, i - tamanho_vizinhança)
            fim_analise = min(tamanho_texto, i + tamanho_vizinhança + 1)

            for j in range(inicio_analise, fim_analise):
                if i == j:
                    continue

                token_vizinho = tokens[j]
                id_vizinho = vocabulario[token_vizinho]

                matriz[id_analisado][id_vizinho] += 1

def exibir_coocorrencia():
            tamanho_vocab = len(vocabulario)
            header = "token".ljust(15) + "".join([id_em_palavra[i].ljust(10) for i in range(tamanho_vocab)])
            print(header)

            for i in range(tamanho_vocab):
                linha = id_em_palavra[i].ljust(15)
                linha += "".join([str(matriz[i][j]).ljust(10) for j in range(tamanho_vocab)])
                print(linha)




# --- Exemplo de Execução ---
if __name__ == "__main__":
    texto_input = ["vai toma no cu jota"]
    

    processar_input(texto_input)
    
    print("Dicionário de IDs:")
    print(vocabulario)
    print("\nMatriz Resultante:")
    exibir_coocorrencia()