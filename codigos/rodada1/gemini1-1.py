#!/usr/bin/env python3

from mininet.log import setLogLevel, info
from mininet.node import Controller
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi

def topology():
    """Cria uma topologia Wi-Fi com duas estações, um ponto de acesso e um controlador SDN."""
    # Inicialização da instância Mininet-WiFi com controlador SDN
    net = Mininet_wifi(controller=Controller)

    # Criação das estações, do ponto de acesso e do controlador
    info("*** Criando nós\n")
    sta1 = net.addStation('sta1', ip='10.0.0.1/8')
    sta2 = net.addStation('sta2', ip='10.0.0.2/8')
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1')
    c0 = net.addController('c0')

    # Configuração das interfaces e parâmetros dos nós sem fio
    info("*** Configurando nós Wi-Fi\n")
    net.configureNodes()

    # Criação dos enlaces sem fio associando as estações ao ponto de acesso
    info("*** Criando enlaces\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Construção da topologia e inicialização do controlador e do ponto de acesso
    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])

    # Execução da CLI para validação da conectividade (ex.: sta1 ping sta2 ou pingall)
    info("*** Executando CLI\n")
    CLI(net)

    # Encerramento da rede e liberação dos recursos
    info("*** Encerrando a rede\n")
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
