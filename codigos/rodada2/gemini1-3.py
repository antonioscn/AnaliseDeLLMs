#!/usr/bin/env python3

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    # Inicializa a rede Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Cria as quatro estações sem fio, dois pontos de acesso e o controlador SDN
    info("*** Criando os nós da topologia\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8', position='20,60,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8', position='20,40,0')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', ip='10.0.0.3/8', position='100,60,0')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', ip='10.0.0.4/8', position='100,40,0')

    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1', position='30,50,0', range=30)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6', position='90,50,0', range=30)
    c0 = net.addController('c0')

    # Configura os parâmetros e interfaces sem fio dos nós
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    # Associa duas estações a cada ponto de acesso e interliga os APs via cabo
    info("*** Criando enlaces sem fio e enlace cabeado entre APs\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)
    net.addLink(ap1, ap2)

    # Constrói a topologia e inicia o controlador e os dois pontos de acesso
    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Abre a interface de linha de comando interativa do Mininet-WiFi
    info("*** Iniciando a CLI\n")
    CLI(net)

    # Encerra todos os processos da simulação e limpa o ambiente
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
