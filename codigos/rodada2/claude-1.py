#!/usr/bin/env python3
"""
Topologia: duas estações sem fio (sta1, sta2) ligadas a um ponto de acesso
(ap1) e gerenciadas pelo controlador SDN c0.
Execução: sudo python3 topologia_2sta_1ap.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Cria a rede com controlador SDN e AP baseado em Open vSwitch
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    info("*** Criando as estações sem fio\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='30,50,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='70,50,0')

    info("*** Criando o ponto de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='50,50,0', range=40)

    info("*** Criando o controlador SDN\n")
    c0 = net.addController('c0')

    # Modelo de propagação do sinal sem fio
    net.setPropagationModel(model="logDistance", exp=3)

    info("*** Configurando os nós sem fio\n")
    # Funciona com versões novas (configureNodes) e antigas (configureWifiNodes)
    if hasattr(net, 'configureNodes'):
        net.configureNodes()
    else:
        net.configureWifiNodes()

    info("*** Associando as estações ao ponto de acesso\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Gera o gráfico 2D da topologia (é só remover se não houver interface gráfica)
    net.plotGraph(max_x=100, max_y=100)

    info("*** Construindo a rede\n")
    net.build()

    info("*** Iniciando o controlador e o ponto de acesso\n")
    c0.start()
    ap1.start([c0])

    info("*** Testando a conectividade entre sta1 e sta2\n")
    net.pingAll()

    info("*** Abrindo a CLI\n")
    CLI(net)

    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
