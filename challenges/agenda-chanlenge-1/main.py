def add_contact(contacts, name, email, telephone, favorite):
    contact = {
        "name": name,
        "email": email,
        "telephone": telephone,
        "favorite": favorite
    }
    contacts.append(contact)

def show_all_contacts(contacts):
    print("\nLista de contatos:")
    for i, contact in enumerate(contacts, start=1):
        print(
            f"{i}. {contact['name']} - "
            f"{contact['email']} - "
            f"{contact['telephone']} - "
            f"Favorito: {contact['favorite']}"
        )
    print("\n")
    
def show_favorites_contacts(contacts):
    print("\nContatos Favoritos:")
    for i, contact in enumerate(contacts, start=1):
        if contact["favorite"]:
             print(
            f"{i}. {contact['name']} - "
            f"{contact['email']} - "
            f"{contact['telephone']}"
        )
    print("\n") 

def get_contact_by_index(contacts, index):
    if 0 <= index < len(contacts):
        return contacts[index]
    return None

def edit_contact(contacts):
    show_all_contacts(contacts)

    if not contacts:
        print("Nenhum contato cadastrado.")
        return

    try:
        index = int(input("Digite o número do contato que deseja editar: ")) - 1
    except ValueError:
        print("Entrada inválida.")
        return

    contact = get_contact_by_index(contacts, index)

    if contact is None:
        print("Contato não encontrado.")
        return

    new_name = input(f"Novo nome ({contact['name']}): ") or contact["name"]
    new_email = input(f"Novo email ({contact['email']}): ") or contact["email"]
    new_telephone = input(f"Novo telefone ({contact['telephone']}): ") or contact["telephone"]

    contact["name"] = new_name
    contact["email"] = new_email
    contact["telephone"] = new_telephone

    print("Contato atualizado com sucesso!")

def delete_contact(contacts):
    show_all_contacts(contacts)

    if not contacts:
        print("Nenhum contato cadastrado.")
        return

    try:
        index = int(input("Digite o número do contato que deseja excluir: ")) - 1
    except ValueError:
        print("Entrada inválida.")
        return

    if 0 <= index < len(contacts):
        removed = contacts.pop(index)
        print(f"Contato {removed['name']} removido com sucesso!")
    else:
        print("Contato não encontrado.")

def mark_as_favorite(contacts):
    show_all_contacts(contacts)

    if not contacts:
        print("Nenhum contato cadastrado.")
        return

    try:
        index = int(input("Digite o número do contato: ")) - 1
    except ValueError:
        print("Entrada inválida.")
        return

    contact = get_contact_by_index(contacts, index)

    if contact is None:
        print("Contato não encontrado.")
        return

    contact["favorite"] = not contact["favorite"]

    status = "favoritado" if contact["favorite"] else "removido dos favoritos"
    print(f"Contato {status} com sucesso!")

contacts = []
while True:
  print('Selecione uma das opções abaixo:')
  print('Digite 1 para Cadastrar Contato')
  print('Digite 2 para Atualizar Contato')
  print('Digite 3 para Excluir Contato')
  print('Digite 4 para Ver Todos os Contato')
  print('Digite 5 para Ver Contatos Favoritos')
  print('Digite 6 para Marcar como favorito')
  print('Digite 7 para Sair do programa')

  option = input("Digite a sua escolha: ")

  if option == "1":
    name = input("Nome: ")
    email = input("Email: ")
    telephone = input("Telefone: ")
    favorite_input = input("Favoritar? (1 = SIM): ")

    add_contact(
        contacts,
        name,
        email,
        telephone,
        favorite=(favorite_input == "1")
    )

    print("Contato cadastrado com sucesso!\n")

  elif option == '2':
    edit_contact(contacts)

  elif option == '3':
    delete_contact(contacts)
      
  elif option == "4":
    show_all_contacts(contacts)

  elif option == "5":
    show_favorites_contacts(contacts)

  elif option == "6":
      mark_as_favorite(contacts)

  elif option == "7":
    print("Encerrando programa...")
    break