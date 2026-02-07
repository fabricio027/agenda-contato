from tabulate import tabulate

def adicionar_contato(nome, telefone, email, favorito= False):
  agenda.append({"nome": nome, "telefone": telefone, "email": email, "favorito": favorito})
  print(f"Contato {nome} adicionado com sucesso!")
  return

def listar_contatos(colunas):
  agenda_com_index = [
    {"#": i+1, **{k: d[k] for k in colunas}} for i, d in enumerate(agenda)
  ]
  print(tabulate(agenda_com_index, headers="keys", tablefmt="grid"))
  return

def listar_contatos_favoritos(colunas):
  agenda_com_index = [
    {"#": i+1, **{k: d[k] for k in colunas}} for i, d in enumerate(agenda) if d["favorito"]
  ]
  print("Favorito(s):\n")
  print(tabulate(agenda_com_index, headers="keys", tablefmt="grid"))
  return

def editar_contato(index, nome, telefone, email):
  agenda[index] = {"nome": nome, "telefone": telefone, "email": email, "favorito": agenda[index]["favorito"]}
  print("Contato editado com sucesso!")
  return

def editar_atributo_favorito(index_contato):
  agenda[index_contato]["favorito"] = False if agenda[index_contato]["favorito"] else True
  return

def apagar_contato(index_contato):
  contato_removido = agenda.pop(index_contato)
  print(f"{contato_removido['nome']} removido com sucesso!")

agenda = []
colunas_listagem = ["nome", "telefone", "email"]

while True:
  print(
    """== MENU AGENDA ==

1. Adicionar contato
2. Listar contatos
3. Editar contato
4. Marcar/Desmarcar contato como favorito
5. Listar contatos favoritos
6. Apagar contato
7. Sair
"""
)
  
  opcao = input("Digite a opção desejada: ")

  if opcao == "1":
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("Email: ")
    favorito = input("Definir como favorito?[s|n]: ")
    favorito_bool = True if favorito[0].lower() == "s" else False
    adicionar_contato(nome, telefone, email, favorito_bool)
  elif opcao == "2":
    listar_contatos(colunas_listagem)
  elif opcao == "3":
    listar_contatos(colunas_listagem)
    id = int(input("Informe o ID do contato para editar: "))
    nome = input("Novo Nome: ")
    telefone = input("Novo Telefone: ")
    email = input("Novo Email: ")
    editar_contato(id - 1, nome, telefone, email)
  elif opcao == "4":
    listar_contatos(colunas_listagem)
    id = int(input("Informe o ID do contato: "))
    contato = agenda[id - 1]
    if contato["favorito"]:
      print(f"{contato['nome']} já está marcado como favorito")
      resp = input("Deseja desmarcá-lo?[s|n]: ")
      if resp.lower() != "s":
        continue
    editar_atributo_favorito(id -1)
  elif opcao == "5":
    listar_contatos_favoritos(colunas_listagem)
  elif opcao == "6":
    listar_contatos(colunas_listagem)
    id = int(input("Informe o ID do contato para remover: "))
    apagar_contato(id - 1)
  elif opcao == "7":
    break