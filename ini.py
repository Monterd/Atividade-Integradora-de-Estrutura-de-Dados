import datetime

class Ocorrencia: 
    def __init__(self, id=None, nome=None, tipo=None, descricao=None, prioridade=None, data_chegada=None, status=None):
        # Inicializa uma ocorrência com os atributos fornecidos
        self.id = id
        self.nome = nome
        self.tipo = tipo
        self.descricao = descricao
        self.prioridade = prioridade
        self.data_chegada = data_chegada
        self.status = status
        

class NoArvore:
    def __init__(self, ocorrencia_recebida):
        self.ocorrencia = ocorrencia_recebida  # O Nó abraça a ocorrência
        self.esquerda = None                   # Bracinho esquerdo (inicia vazio)
        self.direita = None                    # Bracinho direito (inicia vazio)

class ArvoreBusca:
    def __init__(self):
        # A árvore começa vazia, sem nenhuma caixinha no topo
        self.raiz = None 

    def inserir(self, nova_ocorrencia):
        # Se a árvore tá vazia, a nova ocorrência vira a raiz (o topo)
        if self.raiz is None:
            self.raiz = NoArvore(nova_ocorrencia)
        else:
            # Se já tem raiz, a gente chama uma função auxiliar para descer os galhos
            self._inserir_recursivo(self.raiz, nova_ocorrencia)

    def _inserir_recursivo(self, no_atual, nova_ocorrencia):
        # Regra 1: Se o ID novo é MENOR que o ID atual, vamos para a ESQUERDA
        if nova_ocorrencia.id < no_atual.ocorrencia.id:
            # Se o bracinho esquerdo tá vazio, pendura o nó aqui!
            if no_atual.esquerda is None:
                no_atual.esquerda = NoArvore(nova_ocorrencia)
            # Se já tem alguém ocupando o espaço, manda o código descer mais um nível
            else:
                self._inserir_recursivo(no_atual.esquerda, nova_ocorrencia)
                
        # Regra 2: Se o ID novo é MAIOR que o ID atual, vamos para a DIREITA
        elif nova_ocorrencia.id > no_atual.ocorrencia.id:
            # Se o bracinho direito tá vazio, pendura o nó aqui!
            if no_atual.direita is None:
                no_atual.direita = NoArvore(nova_ocorrencia)
            # Se já tem alguém, desce mais um nível pela direita
            else:
                self._inserir_recursivo(no_atual.direita, nova_ocorrencia)

    def buscar(self, id_procurado):
        return self._buscar_recursivo(self.raiz, id_procurado)

    def _buscar_recursivo(self, no_atual, id_procurado):
        if no_atual is None or no_atual.ocorrencia.id == id_procurado:
            return no_atual

        if id_procurado < no_atual.ocorrencia.id:
            return self._buscar_recursivo(no_atual.esquerda, id_procurado)
        else:
            return self._buscar_recursivo(no_atual.direita, id_procurado)

    def remover(self, id_remover):
        self.raiz = self._remover_recursivo(self.raiz, id_remover)

    def _remover_recursivo(self, no_atual, id_remover):
        if no_atual is None:
            return no_atual

        if id_remover < no_atual.ocorrencia.id:
            no_atual.esquerda = self._remover_recursivo(no_atual.esquerda, id_remover)
        elif id_remover > no_atual.ocorrencia.id:
            no_atual.direita = self._remover_recursivo(no_atual.direita, id_remover)
        else:
            # Nó com apenas um filho ou folha
            if no_atual.esquerda is None:
                return no_atual.direita
            elif no_atual.direita is None:
                return no_atual.esquerda

            # Nó com dois filhos: pega o menor da subárvore direita
            temp = self._menor_valor(no_atual.direita)
            no_atual.ocorrencia = temp.ocorrencia
            no_atual.direita = self._remover_recursivo(no_atual.direita, temp.ocorrencia.id)

        return no_atual

    def _menor_valor(self, no):
        atual = no
        while atual.esquerda is not None:
            atual = atual.esquerda
        return atual

class maxheap:
    def __init__(self):
        self.heap = []

    def inserir(self, ocorrencia):
        #insere um elemento na heap e reorganiza a estrutura para manter a propriedade de max-heap
        self.heap.append(ocorrencia)
        self._subir(len(self.heap) - 1)

    def _subir(self, index):
        # Reorganiza a heap para cima, mantendo a propriedade de max-heap
        pai = (index - 1) // 2
        if index > 0 and self.heap[index].prioridade > self.heap[pai].prioridade:
            self.heap[index], self.heap[pai] = self.heap[pai], self.heap[index]
            self._subir(pai)

    def remover_max(self):
        # Remove e retorna o elemento com maior prioridade da heap
        if len(self.heap) == 0:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        
        max_ocorrencia = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._descer(0)
        return max_ocorrencia

    def _descer(self, index):
        # Reorganiza a heap para baixo, mantendo a propriedade de max-heap
        maior = index
        esquerda = 2 * index + 1
        direita = 2 * index + 2

        if esquerda < len(self.heap) and self.heap[esquerda].prioridade > self.heap[maior].prioridade:
            maior = esquerda
        if direita < len(self.heap) and self.heap[direita].prioridade > self.heap[maior].prioridade:
            maior = direita

        if maior != index:
            self.heap[index], self.heap[maior] = self.heap[maior], self.heap[index]
            self._descer(maior)

    def remover_por_id(self, id_remover):
        idx_remover = -1
        for i in range(len(self.heap)):
            if self.heap[i].id == id_remover:
                idx_remover = i
                break
        
        if idx_remover == -1:
            return
            
        ultimo = len(self.heap) - 1
        self.heap[idx_remover], self.heap[ultimo] = self.heap[ultimo], self.heap[idx_remover]
        self.heap.pop()
        
        if idx_remover < len(self.heap):
            self._subir(idx_remover)
            self._descer(idx_remover)


class HashTable:
    def __init__(self, tamanho=100):
        # Tabela com listas vazias para tratar colisões
        self.tamanho = tamanho
        self.tabela = [[] for _ in range(tamanho)]

    def _hash(self, chave):
        soma = sum(ord(c) for c in str(chave))
        return soma % self.tamanho

    def inserir(self, chave, ocorrencia):
        indice = self._hash(chave)
        self.tabela[indice].append(ocorrencia)

    def buscar(self, chave):
        indice = self._hash(chave)
        resultados = []
        for oc in self.tabela[indice]:
            if str(oc.nome).lower() == str(chave).lower() or str(oc.tipo).lower() == str(chave).lower():
                resultados.append(oc)
        return resultados

    def remover(self, chave, id_ocorrencia):
        indice = self._hash(chave)
        for i, oc in enumerate(self.tabela[indice]):
            if oc.id == id_ocorrencia:
                del self.tabela[indice][i]
                break

class SistemaOcorrencias:
    def __init__(self):
        # Estruturas em memória exigidas
        self.lista_geral = []          # Vetor/Lista
        self.fila_chegada = []         # Fila
        self.pilha_historico = []      # Pilha
        
        # Estruturas criadas por ti
        self.arvore_ids = ArvoreBusca() 
        self.heap_prioridades = maxheap() 
        
        # Hash Tables para buscas textuais
        self.hash_nomes = HashTable()   
        self.hash_tipos = HashTable()   

    def cadastrar_ocorrencia(self):
        print("\n--- Novo Cadastro ---")
        try:
            id_oc = int(input("ID da ocorrência: "))
            
            # Validação de ID duplicado na Árvore de Busca
            if self.arvore_ids.buscar(id_oc) is not None:
                print("Erro: Já existe uma ocorrência cadastrada com esse ID!")
                return
                
            nome = input("Nome do solicitante: ")
            tipo = input("Tipo da ocorrência: ")
            descricao = input("Descrição: ")
            prioridade = int(input("Prioridade (1 a 5): "))
            
            # Validação da prioridade
            if not 1 <= prioridade <= 5:
                print("Erro: A prioridade deve ser um número entre 1 e 5.")
                return
            
            data_atual = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            # Cria a ocorrência
            nova_oc = Ocorrencia(id_oc, nome, tipo, descricao, prioridade, data_atual, "Aberto")
            
            # Atualizando TODAS as estruturas conforme o fluxo esperado
            self.lista_geral.append(nova_oc)
            self.fila_chegada.append(nova_oc)
            self.arvore_ids.inserir(nova_oc)
            self.heap_prioridades.inserir(nova_oc)
            self.hash_nomes.inserir(nome, nova_oc)
            self.hash_tipos.inserir(tipo, nova_oc)
            
            # Salva na pilha de histórico
            acao = f"Cadastro da ocorrência ID {id_oc}"
            self.pilha_historico.append(acao)
            
            print("Ocorrência cadastrada com sucesso, tchê!")
        except ValueError:
            print("Erro: ID e Prioridade devem ser números inteiros.")

    def listar_ocorrencias(self):
        print("\n--- Todas as Ocorrências ---")
        if not self.lista_geral:
            print("Nenhuma ocorrência cadastrada.")
            return
        for oc in self.lista_geral:
            print(f"ID: {oc.id} | Nome: {oc.nome} | Tipo: {oc.tipo} | Prioridade: {oc.prioridade} | Status: {oc.status}")

    def atender_fila(self):
        # Descartar ocorrências que já foram atendidas por prioridade ou canceladas
        while self.fila_chegada and self.fila_chegada[0].status != "Aberto":
            self.fila_chegada.pop(0)
            
        if not self.fila_chegada:
            print("\nFila vazia.")
            return
        # pop(0) atende pela ordem de chegada
        atendida = self.fila_chegada.pop(0) 
        atendida.status = "Atendido"
        self.pilha_historico.append(f"Atendimento (Fila) da ocorrência ID {atendida.id}")
        print(f"\nAtendendo ocorrência mais antiga: ID {atendida.id} | {atendida.nome}")

    def atender_prioridade(self):
        atendida = self.heap_prioridades.remover_max()
        
        # Descartar ocorrências que já foram atendidas pela fila ou canceladas
        while atendida and atendida.status != "Aberto":
            atendida = self.heap_prioridades.remover_max()
            
        if not atendida:
            print("\nNenhuma ocorrência válida na Heap.")
            return
        atendida.status = "Atendido"
        self.pilha_historico.append(f"Atendimento (Prioridade) da ocorrência ID {atendida.id}")
        print(f"\nAtendendo ocorrência crítica: ID {atendida.id} | {atendida.nome} | Prioridade: {atendida.prioridade}")

    def buscar_por_id(self):
        try:
            id_busca = int(input("\nID para busca: "))
            no_resultado = self.arvore_ids.buscar(id_busca)
            if no_resultado:
                oc = no_resultado.ocorrencia
                print(f"\nEncontrado: ID {oc.id} | Nome: {oc.nome} | Tipo: {oc.tipo} | Status: {oc.status}")
            else:
                print("\nNão encontrado.")
        except ValueError:
            print("Digite um número válido.")

    def buscar_por_nome_tipo(self):
        escolha = input("\nBuscar por (1) Nome ou (2) Tipo? ")
        termo = input("Digite o termo: ")
        
        resultados = []
        if escolha == '1':
            resultados = self.hash_nomes.buscar(termo)
        elif escolha == '2':
            resultados = self.hash_tipos.buscar(termo)
            
        if resultados:
            for oc in resultados:
                print(f"ID: {oc.id} | Nome: {oc.nome} | Tipo: {oc.tipo}")
        else:
            print("Nenhum registro encontrado.")

    def ordenar_ocorrencias(self):
        # Ordenação manual obrigatória (Bubble Sort)
        n = len(self.lista_geral)
        if n == 0:
            print("\nLista vazia.")
            return
            
        print("\nEscolha o campo para ordenação:")
        print("1. ID")
        print("2. Nome do Solicitante")
        print("3. Prioridade")
        escolha = input("Opção: ")
            
        lista_ord = list(self.lista_geral) 
        for i in range(n):
            for j in range(0, n - i - 1):
                trocar = False
                if escolha == '1':
                    if lista_ord[j].id > lista_ord[j + 1].id: trocar = True
                elif escolha == '2':
                    if str(lista_ord[j].nome).lower() > str(lista_ord[j + 1].nome).lower(): trocar = True
                elif escolha == '3':
                    # Prioridade maior primeiro, então inverte a lógica
                    if lista_ord[j].prioridade < lista_ord[j + 1].prioridade: trocar = True
                else:
                    if lista_ord[j].id > lista_ord[j + 1].id: trocar = True
                    
                if trocar:
                    lista_ord[j], lista_ord[j + 1] = lista_ord[j + 1], lista_ord[j]
                    
        print("\n--- Ocorrências Ordenadas ---")
        for oc in lista_ord:
             print(f"ID: {oc.id} | Nome: {oc.nome} | Prioridade: {oc.prioridade} | Data: {oc.data_chegada}")

    def ver_historico(self):
        if not self.pilha_historico:
            print("\nHistórico vazio.")
            return
            
        print("\nÚltimas ações (Topo da Pilha):")
        for acao in reversed(self.pilha_historico): 
            print("-", acao)

    def desfazer_acao(self):
        if not self.pilha_historico:
            print("\nNenhuma ação para desfazer.")
            return
            
        acao_removida = self.pilha_historico.pop() # LIFO
        
        # Lógica para reverter o status na memória
        partes = acao_removida.split("ID ")
        if len(partes) > 1:
            try:
                id_oc = int(partes[1])
                no_resultado = self.arvore_ids.buscar(id_oc)
                
                if no_resultado:
                    oc = no_resultado.ocorrencia
                    
                    # Se desfizemos um atendimento, volta pra "Aberto" e devolve pra fila/heap
                    if "Atendimento" in acao_removida:
                        oc.status = "Aberto"
                        if "Fila" in acao_removida:
                            self.fila_chegada.insert(0, oc)
                        elif "Prioridade" in acao_removida:
                            self.heap_prioridades.inserir(oc)
                            
                    # Se desfizemos um cadastro, apaga tudo
                    elif "Cadastro" in acao_removida:
                        self.arvore_ids.remover(id_oc)
                        self.heap_prioridades.remover_por_id(id_oc)
                        self.hash_nomes.remover(oc.nome, id_oc)
                        self.hash_tipos.remover(oc.tipo, id_oc)
                        self.lista_geral = [x for x in self.lista_geral if x.id != id_oc]
                        self.fila_chegada = [x for x in self.fila_chegada if x.id != id_oc]
                        
            except ValueError:
                pass
                
        print(f"Ação desfeita: {acao_removida}")

    def menu(self):
        while True:
            print("\n===== SISTEMA DE OCORRÊNCIAS ACADÊMICAS =====")
            print("1- Cadastrar ocorrência")
            print("2- Listar todas as ocorrências")
            print("3- Atender próxima ocorrência pela fila")
            print("4- Atender ocorrência de maior prioridade")
            print("5- Buscar ocorrência por ID")
            print("6- Buscar ocorrências por nome ou tipo")
            print("7- Ordenar ocorrências")
            print("8- Ver histórico de ações")
            print("9- Desfazer última ação")
            print("0 - Sair")
            
            op = input("Escolha uma opção: ")
            
            if op == '1': self.cadastrar_ocorrencia()
            elif op == '2': self.listar_ocorrencias()
            elif op == '3': self.atender_fila()
            elif op == '4': self.atender_prioridade()
            elif op == '5': self.buscar_por_id()
            elif op == '6': self.buscar_por_nome_tipo()
            elif op == '7': self.ordenar_ocorrencias()
            elif op == '8': self.ver_historico()
            elif op == '9': self.desfazer_acao()
            elif op == '0':
                print("Até mais, tchê!")
                break
            else:
                print("Opção inválida!")

if __name__ == "__main__":
    app = SistemaOcorrencias()
    app.menu()