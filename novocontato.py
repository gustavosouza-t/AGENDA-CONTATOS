#Criando um novo contato:
def novo():
    global agenda
    nome = p_nome()
    numb = input("Número: ")
    email = input("E-mail: ")
    agenda.append([nome, numb, email])
    return print('''
    ----- CONTATO ADICIONADO -----
    ''')

def p_nome():
    return input("Nome: ")