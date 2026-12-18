#!/usr/bin/env python3

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    # Inicializa a instância do Mininet-WiFi com suporte ao controlador SDN
    net = Mininet_wifi(controller=Controller)

    # Cria as estações sem fio, o ponto de acesso e o controlador SDN
    info("*** Criando os nós da topologia\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:02', ip='10.0.0.1/8', position='30,50,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:03', ip='10.0.0.2/8', position='70,50,0')
    ap1 = net.addAccessPoint('ap1', ssid='ssid-wifi', mode='g', channel='1', position='50,50,0', range=100)
    c0 = net.addController('c0')

    # Configura as interfaces e parâmetros sem fio dos nós
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    # Estabelece os enlaces sem fio associando as estações ao ponto de acesso
    info("*** Associando as estações ao ponto de acesso\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Constrói a topologia e inicia o controlador e o ponto de acesso
    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])

    # Executa teste automático de conectividade entre as estações
    info("*** Verificando comunicação entre sta1 e sta2\n")
    net.pingAll()

    # Abre a interface de linha de comando interativa para testes manuais
    info("*** Iniciando a CLI do Mininet-WiFi\n")
    CLI(net)

    # Encerra todos os processos e limpa a emulação
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
