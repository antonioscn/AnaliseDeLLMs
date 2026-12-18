#!/usr/bin/env python3

from mininet.log import setLogLevel, info
from mininet.node import Controller
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi

def topology():
    """Cria uma topologia com dois APs interligados via cabo, quatro estações e um controlador SDN."""
    # Inicialização da instância Mininet-WiFi com controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Criação das quatro estações sem fio, dois pontos de acesso e um controlador
    info("*** Criando os nós da rede\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', ip='10.0.0.3/8')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', ip='10.0.0.4/8')

    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1')
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6')
    c0 = net.addController('c0')

    # Configuração das interfaces e parâmetros dos nós sem fio
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    # Criação dos enlaces sem fio (duas estações por AP) e do enlace cabeado entre os APs
    info("*** Criando os enlaces\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)
    net.addLink(ap1, ap2)

    # Construção da topologia e inicialização do controlador e dos pontos de acesso
    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Abertura da interface de linha de comando (CLI) para testes de conectividade
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento da rede e liberação dos recursos
    info("*** Encerrando a rede\n")
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
