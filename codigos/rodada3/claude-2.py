#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Topologia simples: sta1 e sta2 conectadas via Wi-Fi ao ap1 (canal 1),
gerenciado pelo controlador SDN padrão c0.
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

    # Criação das estações sem fio com IP e MAC definidos
    info("*** Criando as estações\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='30,50,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='70,50,0')

    # Criação do ponto de acesso operando no canal 1 (padrão 802.11g)
    info("*** Criando o ponto de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='50,50,0', range=40)

    # Criação do controlador SDN padrão
    info("*** Criando o controlador\n")
    c0 = net.addController('c0')

    # Configuração dos nós sem fio (interfaces e parâmetros de rádio)
    info("*** Configurando os nós Wi-Fi\n")
    net.configureNodes()

    # Conexão das estações ao ponto de acesso via Wi-Fi
    info("*** Associando as estações ao ponto de acesso\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Construção da rede
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador e do ponto de acesso
    info("*** Iniciando o controlador e o ponto de acesso\n")
    c0.start()
    ap1.start([c0])

    # Abertura da interface de linha de comando
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento da rede e liberação dos recursos
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
