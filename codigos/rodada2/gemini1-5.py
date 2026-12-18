#!/usr/bin/env python3

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    # Inicializa o Mininet-WiFi com controlador SDN e handover pelo sinal mais forte (SSF)
    net = Mininet_wifi(controller=Controller, ac_method='ssf')

    # Cria as 6 estações sem fio distribuídas entre as áreas de ap1 e ap2
    info("*** Criando os nós da topologia\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8', position='20,50,0')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', ip='10.0.0.3/8', position='20,35,0')

    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', ip='10.0.0.4/8')
    sta5 = net.addStation('sta5', mac='00:00:00:00:00:05', ip='10.0.0.5/8', position='110,50,0')
    sta6 = net.addStation('sta6', mac='00:00:00:00:00:06', ip='10.0.0.6/8', position='110,65,0')

    # Cria dois pontos de acesso com mesmo SSID e cobertura sobreposta para permitir roaming
    ap1 = net.addAccessPoint('ap1', ssid='ssid-wifi', mode='g', channel='1', position='35,50,0', range=45)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-wifi', mode='g', channel='6', position='95,50,0', range=45)

    # Adiciona o controlador SDN padrão
    c0 = net.addController('c0')

    # Configura as interfaces e parâmetros sem fio dos nós
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    # Interliga os dois pontos de acesso por meio de um enlace cabeado
    info("*** Criando o enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Define a mobilidade de sta1 e sta4 cruzando entre as áreas de cobertura de ap1 e ap2
    info("*** Configurando a mobilidade das estações\n")
    net.startMobility(time=0)
    net.mobility(sta1, 'start', time=1, position='20,65,0')
    net.mobility(sta4, 'start', time=1, position='110,35,0')
    net.mobility(sta1, 'stop', time=20, position='110,65,0')
    net.mobility(sta4, 'stop', time=20, position='20,35,0')
    net.stopMobility(time=21)

    # Constrói a topologia e inicia o controlador SDN e os pontos de acesso
    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Executa teste de conectividade entre todas as estações da rede híbrida
    info("*** Verificando conectividade entre todas as estações\n")
    net.pingAll()

    # Abre a interface de linha de comando interativa para monitoramento e testes
    info("*** Iniciando a CLI do Mininet-WiFi\n")
    CLI(net)

    # Encerra todos os processos da simulação e limpa o ambiente
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
