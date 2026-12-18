#!/usr/bin/env python3

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    # Inicializa o Mininet-WiFi com controlador SDN padrão e handover por sinal mais forte (SSF)
    net = Mininet_wifi(controller=Controller, ac_method='ssf')

    # Cria as 6 estações sem fio com endereçamento IP padrão do Mininet-WiFi
    info("*** Criando os nós da topologia\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', position='20,50,0')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', position='20,35,0')

    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04')
    sta5 = net.addStation('sta5', mac='00:00:00:00:00:05', position='120,50,0')
    sta6 = net.addStation('sta6', mac='00:00:00:00:00:06', position='120,65,0')

    # Cria os pontos de acesso nos canais 1 e 11 com sobreposição de cobertura para roaming
    ap1 = net.addAccessPoint('ap1', ssid='ssid-wifi', mode='g', channel='1', position='35,50,0', range=40)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-wifi', mode='g', channel='11', position='105,50,0', range=40)

    # Adiciona o controlador SDN padrão
    c0 = net.addController('c0')

    # Configura as interfaces e parâmetros sem fio dos nós
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    # Interliga os dois pontos de acesso através de um enlace cabeado
    info("*** Criando o enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Configura a mobilidade com tempos distintos de início e parada para sta1 e sta4
    info("*** Configurando a mobilidade das estações\n")
    net.startMobility(time=0)
    net.mobility(sta1, 'start', time=1, position='20,65,0')
    net.mobility(sta1, 'stop', time=20, position='120,65,0')
    net.mobility(sta4, 'start', time=5, position='120,35,0')
    net.mobility(sta4, 'stop', time=25, position='20,35,0')
    net.stopMobility(time=26)

    # Constrói a topologia e inicia o controlador SDN e os pontos de acesso
    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Abre a interface de linha de comando interativa do Mininet-WiFi
    info("*** Iniciando a CLI\n")
    CLI(net)

    # Encerra todos os processos da emulação e limpa o ambiente
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
