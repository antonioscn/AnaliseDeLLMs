#!/usr/bin/env python3

# Importações necessárias
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mininet.wifi.net import Mininet_wifi
from mininet.cli import CLI


def topology():

    # Criação da rede Mininet-WiFi com controlador SDN
    net = Mininet_wifi(
        controller=Controller,
        link=None
    )

    info("*** Adicionando controlador SDN\n")
    c0 = net.addController(
        'c0',
        controller=Controller,
        ip='127.0.0.1',
        port=6653
    )

    info("*** Adicionando estações sem fio\n")

    sta1 = net.addStation(
        'sta1',
        ip='10.0.0.1/24',
        position='10,20,0'
    )

    sta2 = net.addStation(
        'sta2',
        ip='10.0.0.2/24',
        position='20,20,0'
    )

    info("*** Adicionando ponto de acesso\n")

    ap1 = net.addAccessPoint(
        'ap1',
        ssid='RedeWiFi',
        mode='g',
        channel='1',
        position='15,20,0',
        range=50
    )

    info("*** Configurando propagação sem fio\n")
    net.configureNodes()

    info("*** Construindo a rede\n")
    net.build()

    info("*** Iniciando controlador SDN\n")
    c0.start()

    info("*** Iniciando ponto de acesso\n")
    ap1.start([c0])

    info("*** Iniciando CLI do Mininet-WiFi\n")
    CLI(net)

    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':

    setLogLevel('info')

    try:
        topology()
    except KeyboardInterrupt:
        info("\n*** Simulação interrompida pelo usuário\n")
