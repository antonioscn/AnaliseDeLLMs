#!/usr/bin/env python3

from mininet.log import setLogLevel, info
from mininet.node import Controller
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi

def topology():
    """Cria uma topologia Wi-Fi simples com duas estações, um AP e um controlador SDN."""
    # Inicialização da instância Mininet-WiFi utilizando o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Criação das estações sem fio, do ponto de acesso no canal 1 e do controlador
    info("*** Criando os nós da rede\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8')
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1')
    c0 = net.addController('c0')

    # Configuração das interfaces e parâmetros dos nós sem fio
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    # Criação dos enlaces sem fio conectando as estações ao ponto de acesso
    info("*** Criando os enlaces Wi-Fi\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Construção da topologia e inicialização do controlador e do ponto de acesso
    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])

    # Abertura da interface de linha de comando (CLI) para interação e testes
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento da rede e liberação dos recursos alocados
    info("*** Encerrando a rede\n")
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
