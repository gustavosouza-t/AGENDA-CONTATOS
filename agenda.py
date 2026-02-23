#
def menu(): #função para exibir o menu e solicitar a opção
    print('''
    ------------- MENU -------------
        1. Adicionar Contato
        2. Editar Contato
        3. Pesquisar Contato
        4. Exibir Lista de Contatos
        5. Excluir Contato
        6. Finalizar Navegação 
    --------------------------------
    ''')
    return float(input("Selecione uma opção: "))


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


#Editando um contato:
def editar():
    p = pesquisa(p_nome())
    if p != None:
        nome = agenda[p][0]
        print("Nome: ", nome)
        numb = input("Número: ")
        email = input("E-mail: ")
        agenda[p] = [nome, numb, email]
        print('''
        ----- CONTATO MODIFICADO -----''')
    else:
        print('''
        ----- CONTATO NÃO ENCONTRADO -----''')


#função de apoio para pesquisa de nomes:
def pesquisa(nome):
    name = nome.lower()
    for d, e in enumerate(agenda):
        if e[0].lower() == name:
            return d
    return None


#Pesquisando contatos:
def pesquisar():
    p = pesquisa(p_nome())
    if p != None:
        nome = agenda[p][0]
        numb = agenda[p][1]
        email = agenda[p][2]
        listar_dados(nome, numb, email)
    else:
        print('''
        ----- CONTATO NÃO ENCONTRADO -----''')

#função de apoio para o pesquisar
def listar_dados(nome, numb, email):
    print('''
    Nome: %s
    Número: %s
    E-mail: %s''' %(nome, numb, email))


#Exibindo os contatos:
def exibir():
    print('''
    ----- CONTATOS DA AGENDA -----''')
    for e in agenda:
        listar_dados(e[0], e[1], e[2])
        print('''
        ----- FIM DA AGENDA -----''')

#Apagando contato
def apagar():
    global agenda
    nome = p_nome()
    p = pesquisa(nome)
    if p != None:
        nome = agenda[p][0]
        print("Nome: ", nome)
        sure = input('''
        Você deseja excluir esse contato? ''')
        if sure == "sim" or sure == "Sim" or sure == "S" or sure == "SIM" or sure == "s":
            del agenda[p]
            print('''
            ----- CONTATOS EXCLUÍDO -----''')
        else:
            exit()
    else:
        print('''
        ----- CONTATO NÃO ENCONTRADO -----''')


#
agenda = []

# CÓDIGO PRINCIPAL - EXECUÇÃO
while True:
    opc = menu()
    if 0 == opc:
        print("Opção invalida!")
    elif opc > 6:
        print("Opção invalida!")
    elif opc == 6:
        break
    elif opc == 1:
        novo()
    elif opc == 2:
        editar()
    elif opc == 3:
        pesquisar()
    elif opc == 4:
        exibir()
    elif opc == 5:
        apagar()


