#!/usr/bin/env python3

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    # Inicializa a rede Mininet-WiFi utilizando o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Adiciona as estações sem fio, o ponto de acesso no canal 1 e o controlador
    info("*** Criando os nós da rede\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:02', ip='10.0.0.1/8', position='30,50,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:03', ip='10.0.0.2/8', position='70,50,0')
    ap1 = net.addAccessPoint('ap1', ssid='wifi-ssid', mode='g', channel='1', position='50,50,0', range=100)
    c0 = net.addController('c0')

    # Configura os parâmetros e interfaces sem fio dos nós criados
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    # Cria os enlaces sem fio conectando sta1 e sta2 ao ponto de acesso ap1
    info("*** Conectando as estações ao ponto de acesso\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Constrói a topologia e inicializa o controlador SDN e o ponto de acesso
    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])

    # Abre a interface de linha de comando interativa do Mininet-WiFi
    info("*** Iniciando a CLI\n")
    CLI(net)

    # Encerra todos os processos da simulação e limpa a rede
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
