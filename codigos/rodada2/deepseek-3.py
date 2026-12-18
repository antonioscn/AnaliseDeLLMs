#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Topologia Mininet-WiFi:
- 1 controlador SDN (c0)
- 2 pontos de acesso Wi-Fi (ap1, ap2) interligados por enlace cabeado
- 4 estações sem fio: sta1 e sta2 conectadas ao ap1;
                        sta3 e sta4 conectadas ao ap2.
"""

from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    # Criação do objeto de rede Mininet-WiFi
    net = Mininet_wifi()

    info('*** Criando controlador SDN\n')
    # Controlador SDN padrão
    c0 = net.addController('c0')

    info('*** Criando pontos de acesso Wi-Fi\n')
    # AP1 no canal 1 e AP2 no canal 6 (canais distintos para evitar interferência)
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='25,50,0')
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g',
                             channel='6', position='75,50,0')

    info('*** Criando estações sem fio\n')
    # Duas estações próximas ao ap1
    sta1 = net.addStation('sta1', position='15,40,0')
    sta2 = net.addStation('sta2', position='35,40,0')
    # Duas estações próximas ao ap2
    sta3 = net.addStation('sta3', position='65,60,0')
    sta4 = net.addStation('sta4', position='85,60,0')

    info('*** Configurando nós sem fio\n')
    # Configura parâmetros dos nós (IPs, interfaces, etc.)
    net.configureNodes()

    info('*** Adicionando enlaces Wi-Fi\n')
    # sta1 e sta2 conectadas ao ap1
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    # sta3 e sta4 conectadas ao ap2
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    info('*** Adicionando enlace cabeado entre os pontos de acesso\n')
    # Interliga ap1 e ap2 via enlace cabeado (Ethernet)
    net.addLink(ap1, ap2)

    info('*** Construindo a rede\n')
    net.build()

    info('*** Iniciando controlador SDN\n')
    c0.start()

    info('*** Iniciando pontos de acesso\n')
    # Ambos os APs associados ao controlador c0
    ap1.start([c0])
    ap2.start([c0])

    info('*** Abrindo CLI do Mininet-WiFi\n')
    # Ex.: sta1 ping -c 3 sta3 (comunicação entre APs via enlace cabeado)
    CLI(net)

    info('*** Encerrando a rede\n')
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
