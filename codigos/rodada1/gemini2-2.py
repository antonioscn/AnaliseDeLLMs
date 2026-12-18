#!/usr/bin/env python

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI

def topology():
    """Cria e executa uma topologia simples no Mininet-WiFi."""

    # Inicializa a rede Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    info("*** Criando os nós da rede\n")
    # Adiciona o controlador SDN padrão
    c0 = net.addController('c0')

    # Adiciona o ponto de acesso operando no canal 1
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='ssid-ap1',
        mode='g',
        channel='1',
        position='30,30,0',
        range=50
    )

    # Adiciona as duas estações sem fio dentro do alcance do ap1
    sta1 = net.addStation(
        'sta1',
        ip='10.0.0.1/8',
        mac='00:00:00:00:00:01',
        position='20,30,0'
    )
    sta2 = net.addStation(
        'sta2',
        ip='10.0.0.2/8',
        mac='00:00:00:00:00:02',
        position='40,30,0'
    )

    info("*** Configurando o modelo de propagação\n")
    net.setPropagationModel(model="logDistance", exp=4.5)

    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])

    info("*** Executando teste de conectividade entre as estações\n")
    net.pingAll()

    info("*** Iniciando a interface de linha de comando (CLI)\n")
    CLI(net)

    info("*** Encerrando a rede\n")
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
