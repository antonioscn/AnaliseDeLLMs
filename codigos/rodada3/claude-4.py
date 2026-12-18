#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Topologia com dois APs interligados por cabo e controlador SDN padrão:
  ap1 (canal 1, x=30)  -> sta1, sta2
  ap2 (canal 6, x=120) -> sta3, sta4
  ap1 <--- enlace cabeado ---> ap2
Execução: sudo python3 topologia_dois_aps_canais.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador padrão e APs baseados em Open vSwitch
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    # Estações da célula do ap1, posicionadas dentro do seu alcance
    info("*** Criando as estações\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='20,40,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='40,40,0')

    # Estações da célula do ap2, fora do alcance do ap1
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03',
                          ip='10.0.0.3/8', position='110,40,0')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04',
                          ip='10.0.0.4/8', position='130,40,0')

    # Pontos de acesso em canais não sobrepostos (1 e 6) e células separadas
    info("*** Criando os pontos de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='30,50,0', range=30)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g',
                             channel='6', position='120,50,0', range=30)

    # Controlador SDN padrão
    info("*** Criando o controlador\n")
    c0 = net.addController('c0')

    # Configuração dos nós sem fio
    info("*** Configurando os nós Wi-Fi\n")
    net.configureNodes()

    # Associação Wi-Fi de cada estação ao seu ponto de acesso
    info("*** Associando as estações aos pontos de acesso\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    # Enlace cabeado entre os pontos de acesso
    info("*** Criando o enlace cabeado ap1 <-> ap2\n")
    net.addLink(ap1, ap2)

    # Construção da rede
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador e dos pontos de acesso
    info("*** Iniciando o controlador e os pontos de acesso\n")
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Abertura da interface de linha de comando
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento da rede
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
