

class Tarefa:

 
    def __init__(self, id, nome, descricao, status="em andamento"):
        self.id = id
        self.nome = nome
        self.descricao = descricao
        self.status = status

    def __repr__(self):

        return f"Tarefa(id={self.id}, nome='{self.nome}', status='{self.status}')"

class GerenciadorDeTarefas:
 
    def __init__(self):
        self._tarefas = []
        self._proximo_id = 1

    def adicionar_tarefa(self, nome, descricao):
        """
        REQ-01
        """
        if not nome:
            return None 
            
        nova_tarefa = Tarefa(id=self._proximo_id, nome=nome, descricao=descricao)
        self._tarefas.append(nova_tarefa)
        self._proximo_id += 1
        return nova_tarefa

    def listar_tarefas(self):
     
        return self._tarefas[:]
        
    def buscar_tarefa(self, tarefa_id):
    
        for tarefa in self._tarefas:
            if tarefa.id == tarefa_id:
                return tarefa
        return None

    def marcar_como_concluida(self, tarefa_id):
        """
        REQ-02
        """
        tarefa = self.buscar_tarefa(tarefa_id)
        if tarefa:
            tarefa.status = "concluída"
            return tarefa
        return None

    def marcar_como_em_andamento(self, tarefa_id):
        """
        REQ-03
        """
        tarefa = self.buscar_tarefa(tarefa_id)
        if tarefa:
            tarefa.status = "em andamento"
            return tarefa
        return None

    def editar_tarefa(self, tarefa_id, nome, descricao):
        """
        REQ-04
        """
        tarefa = self.buscar_tarefa(tarefa_id)
        if tarefa:
            tarefa.nome = nome
            tarefa.descricao = descricao
            return tarefa
        return None

    def excluir_tarefa(self, tarefa_id):
        """
        REQ-05
        """
        tarefa = self.buscar_tarefa(tarefa_id)
        if tarefa:
            self._tarefas.remove(tarefa)
            return True
        return False
