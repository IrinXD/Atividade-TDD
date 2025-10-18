import unittest
from tarefa import GerenciadorDeTarefas


class TestGerenciadorDeTarefas(unittest.TestCase):

    def setUp(self):

        self.gerenciador = GerenciadorDeTarefas()

    def test_adicionar_tarefa_com_sucesso_ct001(self):
        """
        Teste CT_001 
        """
        print("\nExecutando CT_001: Adicionar Tarefa com Sucesso")
        nome = "Revisar Documento"
        descricao = "Revisar o documento de especificação de requisitos."
        tarefa_adicionada = self.gerenciador.adicionar_tarefa(nome, descricao)
        
        self.assertIsNotNone(tarefa_adicionada)
        self.assertEqual(tarefa_adicionada.nome, nome)
        self.assertEqual(tarefa_adicionada.descricao, descricao)
        self.assertEqual(tarefa_adicionada.status, "em andamento")
        self.assertIn(tarefa_adicionada, self.gerenciador.listar_tarefas())
        print("CT_001: Passou")

    def test_marcar_tarefa_como_concluida_ct002(self):
        """
        Teste CT_002 
        """
        print("\nExecutando CT_002: Marcar Tarefa como Concluída")
        tarefa = self.gerenciador.adicionar_tarefa("Lavar louça", "Lavar toda a louça da pia.")
        
        tarefa_concluida = self.gerenciador.marcar_como_concluida(tarefa.id)
        
        self.assertIsNotNone(tarefa_concluida)
        self.assertEqual(tarefa_concluida.status, "concluída")
        print("CT_002: Passou")

    def test_marcar_tarefa_como_em_andamento_ct003(self):
        """
        Teste CT_003 
        """
        print("\nExecutando CT_003: Marcar Tarefa como Em Andamento")
        tarefa = self.gerenciador.adicionar_tarefa("Ler livro", "Ler capítulo 5.")
        self.gerenciador.marcar_como_concluida(tarefa.id) # Primeiro conclui
        
        tarefa_em_andamento = self.gerenciador.marcar_como_em_andamento(tarefa.id) # Depois volta para 'em andamento'
        
        self.assertIsNotNone(tarefa_em_andamento)
        self.assertEqual(tarefa_em_andamento.status, "em andamento")
        print("CT_003: Passou")

    def test_editar_tarefa_existente_ct004(self):
        """
        Teste CT_004
        """
        print("\nExecutando CT_004: Editar Tarefa Existente")
        tarefa = self.gerenciador.adicionar_tarefa("Fazer compras", "Comprar pão e leite.")
        
        novo_nome = "Fazer compras da semana"
        nova_descricao = "Comprar pão, leite, ovos e frutas."
        
        tarefa_editada = self.gerenciador.editar_tarefa(tarefa.id, novo_nome, nova_descricao)
        
        self.assertIsNotNone(tarefa_editada)
        self.assertEqual(tarefa_editada.nome, novo_nome)
        self.assertEqual(tarefa_editada.descricao, nova_descricao)
        print("CT_004: Passou")

    def test_excluir_tarefa_com_sucesso_ct005(self):
        """
        Teste CT_005 
        """
        print("\nExecutando CT_005: Excluir Tarefa com Sucesso")
        tarefa = self.gerenciador.adicionar_tarefa("Pagar conta", "Pagar conta de luz.")
        
        resultado = self.gerenciador.excluir_tarefa(tarefa.id)
        tarefa_buscada = self.gerenciador.buscar_tarefa(tarefa.id)
        
        self.assertTrue(resultado)
        self.assertIsNone(tarefa_buscada)
        print("CT_005: Passou")

if __name__ == '__main__':
    unittest.main(verbosity=2)
