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