#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cenário: Rede Wi-Fi simples com 2 estações, 1 AP e 1 controlador SDN.
As estações se conectam ao AP via Wi-Fi e comunicam-se entre si.
"""

from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI

def topology():
    """Cria a topologia: 1 controlador, 1 AP e 2 estações Wi-Fi."""

    # Cria a rede Mininet-WiFi
    net = Mininet_wifi()

    info('*** Criando estações (sta1, sta2)\n')
    sta1 = net.addStation('sta1', ip='10.0.0.1/24', position='30,50,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/24', position='70,50,0')

    info('*** Criando ponto de acesso (ap1)\n')
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='50,50,0',
                             range=60)

    info('*** Criando controlador SDN (c0)\n')
    c0 = net.addController('c0', controller=None)

    info('*** Configurando nós\n')
    net.configureNodes()

    info('*** Adicionando enlaces (estações -> AP via Wi-Fi)\n')
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    info('*** Construindo a rede\n')
    net.build()

    info('*** Iniciando controlador c0\n')
    c0.start()

    info('*** Iniciando ponto de acesso ap1\n')
    ap1.start([c0])

    info('*** Iniciando mobilidade\n')
    net.startMobility()

    # Movimenta as estações até a posição definida (associação ao AP)
    net.mobility(sta1, 'start', time=1)
    net.mobility(sta2, 'start', time=1)
    net.stopMobility(time=2)

    info('*** Abrindo CLI\n')
    CLI(net)

    info('*** Encerrando rede\n')
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
