palavras = ['gato', 'cachorro', 'gato', 'pássaro', 'gato', 'cachorro', 'peixe']
contagem_animais = {}

for palavra in palavras:
    # Obtém o valor atual da chave 'palavra', ou 0 se não existir.
    # Em seguida, adiciona 1 e atribui o resultado à chave 'palavra'.
    contagem_animais[palavra] = contagem_animais.get(palavra, 0) + 1

print(contagem_animais)
# Saída: {'gato': 3, 'cachorro': 2, 'pássaro': 1, 'peixe': 1}
