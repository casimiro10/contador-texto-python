def analisador_texto(texto):
    resultado = {}

    texto = texto.lower()  

    caracteres = [c for c in texto if c.isalpha()] 
    resultado["total_caracteres"] = len(caracteres)

    palavras = texto.split()
    resultado["total_palavras"] = len(palavras) 

    frequencia = {}
    for c in caracteres:
        if c in frequencia:
            frequencia[c] += 1
        else:
            frequencia[c] = 1

    resultado["frequencia_letras"] = frequencia
    return resultado

if __name__ == "__main__":
    texto = input ("Digite um texto:")
    analise = analisador_texto(texto)

    print("\n--- Análise do Texto ---")
    print(f"Total de palavras: {analise['total_palavras']}")
    print(f"Total de caracteres (letras): {analise['total_caracteres']}")
    print("\nFrequência de letras:")
    for letra, qtd in sorted(analise["frequencia_letras"].items()):
        print(f"{letra}: {qtd}")
