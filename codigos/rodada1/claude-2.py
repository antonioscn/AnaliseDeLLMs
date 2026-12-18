#!/usr/bin/env python3
"""
Topologia simples Mininet-WiFi:
- 2 estações sem fio (sta1, sta2)
- 1 ponto de acesso (ap1) operando no canal 1
- 1 controlador SDN padrão (c0)
Execução: sudo python3 topologia_simples.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador padrão e AP baseado em Open vSwitch
    info("*** Criando a rede\n")
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    # Estações sem fio com MAC, IP e posição dentro do alcance do AP
    info("*** Adicionando estações\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='30,50,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='70,50,0')

    # Ponto de acesso no canal 1, padrão 802.11g
    info("*** Adicionando ponto de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='50,50,0', range=40)

    # Controlador SDN padrão
    info("*** Adicionando controlador\n")
    c0 = net.addController('c0')

    # Configuração dos nós sem fio (rádios, interfaces e parâmetros Wi-Fi)
    info("*** Configurando nós sem fio\n")
    net.configureNodes()

    # Enlaces Wi-Fi: associação das estações ao ap1
    info("*** Criando enlaces Wi-Fi\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Construção da rede
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador e do ponto de acesso vinculado a ele
    info("*** Iniciando controlador e ponto de acesso\n")
    c0.start()
    ap1.start([c0])

    # Interface de linha de comando para testes (ex.: sta1 ping sta2)
    info("*** Executando CLI\n")
    CLI(net)

    # Encerramento da rede e liberação dos recursos
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
