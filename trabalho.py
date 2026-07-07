from abc import ABC, abstractmethod
from datetime import datetime

class Notificavel(ABC):

    @abstractmethod
    def notificar(self, destino, mensagem):
        pass

class ConsoleNotificador(Notificavel):

    def notificar(self, destino, mensagem):
        print(f"[AVISO] {destino}: {mensagem}")

class EmailNotificador(Notificavel):

    def notificar(self, destino, mensagem):
        print(f"[EMAIL] {destino}: {mensagem}")

class TipoAtendimento(ABC):

    @abstractmethod
    def descricao(self):
        pass

class AtendimentoRemoto(TipoAtendimento):

    def descricao(self):
        return "Remoto"

class AtendimentoPresencial(TipoAtendimento):

    def descricao(self):
        return "Presencial"

class Prioridade(ABC):

    @abstractmethod
    def descricao(self):
        pass

class PrioridadeMedia(Prioridade):

    def descricao(self):
        return "Média"


class PrioridadeAlta(Prioridade):

    def descricao(self):
        return "Alta"


class PrioridadeCritica(Prioridade):

    def descricao(self):
        return "Crítica"
    
class Tecnico:

    def __init__(self, nome, especialidade):

        self.nome = nome
        self.especialidade = especialidade

class Chamado:

    contador = 1

    def __init__(self, titulo, solicitante, prioridade):

        self.id = Chamado.contador
        Chamado.contador += 1

        self.titulo = titulo
        self.solicitante = solicitante
        self.prioridade = prioridade

        self.status = "Aberto"
        self.historico = []
 

    def registrar(self, mensagem):

        hora = datetime.now().strftime("%H:%M")

        self.historico.append(
            f"[{hora}] {mensagem}"
        )

    def __str__(self):

        tecnico = (
            self.tecnico.nome
        )


        return (
            f"#{self.id} | "
            f"{self.tipo()} | "
            f"{self.solicitante} | "
            f"{self.prioridade.descricao()} | "
            f"{self.status} | "
            f"Motivo: {self.titulo} | "
            f"Técnico: {tecnico}"
        )

class ChamadoHardware(Chamado):

    def tipo(self):
        return "Hardware"


class ChamadoSoftware(Chamado):

    def tipo(self):
        return "Software"


class ChamadoRede(Chamado):

    def tipo(self):
        return "Rede"

class GerenciadorChamados:

    def __init__(self):

        self.chamados = []

    def abrir_chamado(self, chamado):

        self.chamados.append(chamado)

        chamado.registrar("Chamado aberto" )

    def listar_chamados(self):

        return self.chamados

class ServicoAtendimento:

    def __init__(self, notificador):

        self.notificador = notificador

    def atribuir_tecnico(self,chamado,tecnico,tipo_atendimento):

        chamado.tecnico = tecnico

        chamado.status = "Em andamento"

        chamado.registrar(
            f"Técnico {tecnico.nome} atribuído - "
            f"{tipo_atendimento.descricao()}"
        )

        self.notificador.notificar(
            tecnico.nome,
            f"Você recebeu o chamado #{chamado.id}"
        )

    def resolver_chamado(self,chamado,solucao):

        chamado.status = "Resolvido"

        chamado.registrar(
            f"Solução aplicada: {solucao}"
        )

    def fechar_chamado(self,chamado):

        chamado.status = "Fechado"

        chamado.registrar(
            "Chamado encerrado"
        )

if __name__ == "__main__":

    notificador = ConsoleNotificador()

    gerenciador = GerenciadorChamados()

    servico = ServicoAtendimento(
        notificador
    )

    carlos = Tecnico(
        "Carlos",
        "Redes"
    )

    ana = Tecnico(
        "Ana",
        "Hardware"
    )

    c1 = ChamadoRede(
        "Internet caiu",
        "financeiro@empresa.com",
        PrioridadeAlta()
    )

    c2 = ChamadoHardware(
        "PC não liga",
        "rh@empresa.com",
        PrioridadeCritica()
    )

    c3 = ChamadoSoftware(
        "Erro no sistema",
        "ti@empresa.com",
        PrioridadeMedia()
    )

    gerenciador.abrir_chamado(c1)
    gerenciador.abrir_chamado(c2)
    gerenciador.abrir_chamado(c3)

    servico.atribuir_tecnico(
        c1,
        carlos,
        AtendimentoRemoto()
    )

    servico.atribuir_tecnico(
        c2,
        ana,
        AtendimentoPresencial()
    )

    servico.atribuir_tecnico(
        c3,
        carlos,
        AtendimentoRemoto()
    )
    servico.resolver_chamado(c1, "Roteador reiniciado")
    servico.fechar_chamado(c1)

    servico.resolver_chamado(c2, "Fonte substituída")
    servico.fechar_chamado(c2)

    servico.resolver_chamado(c3, 'Reiniciou o sistema')
    servico.fechar_chamado(c3)
    
    print("\n CHAMADOS\n")

    for chamado in gerenciador.listar_chamados():
        print(chamado)

        for evento in chamado.historico:
            print(f"  {evento}")

    print()