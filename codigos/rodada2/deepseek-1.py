#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cenário: Rede Wi-Fi simples com 2 estações, 1 ponto de acesso e 1 controlador SDN.
As estações se conectam ao AP via Wi-Fi e conseguem se comunicar entre si.
"""

from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    # Criação do objeto de rede Mininet-WiFi
    net = Mininet_wifi()

    info('*** Criando controlador SDN\n')
    c0 = net.addController('c0')

    info('*** Criando ponto de acesso\n')
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='50,50,0')

    info('*** Criando estações sem fio\n')
    sta1 = net.addStation('sta1', position='30,50,0')
    sta2 = net.addStation('sta2', position='70,50,0')

    info('*** Configurando nós\n')
    net.configureNodes()

    info('*** Adicionando enlaces Wi-Fi\n')
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    info('*** Construindo a rede\n')
    net.build()

    info('*** Iniciando controlador SDN\n')
    c0.start()

    info('*** Iniciando ponto de acesso\n')
    ap1.start([c0])

    info('*** Iniciando mobilidade\n')
    net.startMobility()

    info('*** Executando CLI\n')
    CLI(net)

    info('*** Parando mobilidade\n')
    net.stopMobility()

    info('*** Encerrando a rede\n')
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
