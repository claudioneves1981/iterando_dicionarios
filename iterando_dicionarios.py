contatos = {
    "guilherme@gmail.com": {"nome": "Guilherme", "telefone": "123456789"},
    "giovanna@gmail.com": {"nome": "Giovanna", "telefone": "987654321"},
    "chappie@gmail.com": {"nome": "Chappie", "telefone": "555555555"},
    "melaine@gmail.com": {"nome": "Melaine", "telefone": "111111111"},
}

for chave in contatos:
    #print(chave)
    print(chave, contatos[chave])

for chave, valor in contatos.items():
    print(chave, valor)