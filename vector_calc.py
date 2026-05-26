from typing import List

vetor_inicial = [7, 8, 8, 8]

matriz_coocorrencia = [
    [0,1,0,0],
    [1,0,1,0],
    [0,1,0,1],
    [0,0,1,0],
    ]

def multiplicar_matriz_vetor(matriz, vetor):
    resultado = []
    for linha in matriz:
        resultado.append(produto_escalar(linha, vetor))
    return resultado

def produto_escalar(v1: List[float], v2: List[float]): 
    #Calculo de produtor escalar (multiplicar um vetor pelo outro)
    return sum(a * b for a, b in zip(v1, v2))

def magnitude(vetor):
    return sum(x**2 for x in vetor) ** 0.5

def normalizar(vetor):
    mag = magnitude(vetor)

    if mag == 0:
        return vetor
    
    return [x/ mag for x in vetor]

def calcular_coordenadas(matriz, vetor_inicial, iteracoes=15):
    # Executa o loop para estabilizar os números (convergência)
    vetor_atual = vetor_inicial
    
    for _ in range(iteracoes):
        vetor_gerado = multiplicar_matriz_vetor(matriz, vetor_atual)
        vetor_atual = normalizar(vetor_gerado)
        
    return vetor_atual

def similaridade_cosseno(v1, v2):
    # Calcula o tamanho físico dos dois vetores
    mag1 = magnitude(v1)
    mag2 = magnitude(v2)
    
    # Evita divisão por zero caso o vetor seja nulo
    if mag1 == 0 or mag2 == 0:
        return 0.0
    
    # Aplica a fórmula matemática
    return produto_escalar(v1, v2) / (mag1 * mag2)

def calcular_embeddings_svd(matriz_original, num_dimensoes=2):
    """
    Extrai múltiplas dimensões gerando o vetor denso (embedding) final para cada palavra.
    """
    tamanho = len(matriz_original)
    
    # Cria uma cópia da matriz para podermos subtrair (Deflação) sem destruir a original
    matriz_atual = [linha[:] for linha in matriz_original]
    
    # Onde vamos guardar as coordenadas [x, y] de cada palavra
    embeddings = [[] for _ in range(tamanho)]
    
    for _ in range(num_dimensoes):
        vetor_atual = [1.0] * tamanho
        
        # 1. Encontra o eixo principal (Método da Potência)
        for _ in range(15):
            vetor_gerado = multiplicar_matriz_vetor(matriz_atual, vetor_atual)
            vetor_atual = normalizar(vetor_gerado)
            
        autovetor = vetor_atual
        
        # 2. Descobre a Força (Autovalor) deste eixo
        vetor_sem_norm = multiplicar_matriz_vetor(matriz_atual, autovetor)
        autovalor = magnitude(vetor_sem_norm)
        
        # 3. Adiciona a nova coordenada para cada palavra
        for i in range(tamanho):
            embeddings[i].append(autovetor[i])
            
        # 4. Deflação: Apaga esse padrão da matriz para podermos achar o próximo eixo
        for i in range(tamanho):
            for j in range(tamanho):
                # A matemática da subtração vetorial
                matriz_atual[i][j] -= autovalor * (autovetor[i] * autovetor[j])
                
    return embeddings