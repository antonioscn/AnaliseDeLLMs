#!/usr/bin/env python3
"""
Topologia básica Mininet-WiFi:
- 2 estações sem fio (sta1, sta2)
- 1 ponto de acesso (ap1)
- 1 controlador SDN (c0)
As estações se associam ao ap1 via Wi-Fi e se comunicam entre si.
Execução: sudo python3 topologia_basica.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador e AP do tipo OVS
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    # Adição das estações sem fio com IP, MAC e posição
    info("*** Criando estações\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='30,50,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='70,50,0')

    # Adição do ponto de acesso (SSID, modo 802.11g, canal 1, alcance)
    info("*** Criando ponto de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='50,50,0', range=40)

    # Adição do controlador SDN
    info("*** Criando controlador\n")
    c0 = net.addController('c0')

    # Configuração dos nós sem fio (interfaces, rádios e parâmetros)
    info("*** Configurando nós Wi-Fi\n")
    net.configureNodes()

    # Associação das estações ao ponto de acesso via Wi-Fi
    info("*** Associando estações ao AP\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Construção da rede
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador e do ponto de acesso
    info("*** Iniciando controlador e AP\n")
    c0.start()
    ap1.start([c0])

    # Teste rápido de conectividade entre as estações
    info("*** Testando conectividade\n")
    net.pingAll()

    # CLI interativa para testes manuais (ex.: sta1 ping sta2)
    info("*** Executando CLI\n")
    CLI(net)

    # Encerramento da rede
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
