#!/usr/bin/env python3
"""
Topologia simples no Mininet-WiFi:
- Duas estações sem fio: sta1 e sta2
- Um ponto de acesso no canal 1: ap1
- Um controlador SDN padrão: c0
Execução: sudo python3 topologia_simples.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador padrão e AP baseado em Open vSwitch
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    info("*** Criando as estações sem fio\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='30,50,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='70,50,0')

    info("*** Criando o ponto de acesso no canal 1\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='50,50,0', range=40)

    info("*** Criando o controlador SDN padrão\n")
    c0 = net.addController('c0')

    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    info("*** Conectando as estações ao ponto de acesso via Wi-Fi\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    info("*** Construindo a rede\n")
    net.build()

    info("*** Iniciando o controlador e o ponto de acesso\n")
    c0.start()
    ap1.start([c0])

    info("*** Abrindo a interface de linha de comando (CLI)\n")
    CLI(net)

    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
