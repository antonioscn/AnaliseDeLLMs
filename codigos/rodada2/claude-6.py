#!/usr/bin/env python3
"""
Topologia híbrida com mobilidade no Mininet-WiFi:
- ap1 (canal 1) e ap2 (canal 11), interligados por um enlace cabeado
- sta1, sta2 e sta3 começam em ap1; sta4, sta5 e sta6 começam em ap2
- sta1 vai de ap1 para ap2 e sta4 vai de ap2 para ap1, com tempos diferentes
- Controlador SDN padrão: c0
- Endereçamento IP padrão do Mininet-WiFi (10.0.0.1/8 a 10.0.0.6/8)
Execução: sudo python3 topologia_hibrida_mobilidade.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador padrão e APs baseados em Open vSwitch
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    info("*** Criando as estações sem fio (IP padrão automático)\n")
    # Estações da célula de ap1 (sta1 é móvel, então sua posição vem da mobilidade)
    sta1 = net.addStation('sta1')
    sta2 = net.addStation('sta2', position='30,40,0')
    sta3 = net.addStation('sta3', position='40,30,0')
    # Estações da célula de ap2 (sta4 é móvel, então sua posição vem da mobilidade)
    sta4 = net.addStation('sta4')
    sta5 = net.addStation('sta5', position='110,60,0')
    sta6 = net.addStation('sta6', position='100,30,0')

    info("*** Criando os pontos de acesso (canais 1 e 11)\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='40,50,0', range=35)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='11',
                             position='100,50,0', range=35)

    info("*** Criando o controlador SDN padrão\n")
    c0 = net.addController('c0')

    # Modelo de propagação do sinal sem fio
    net.setPropagationModel(model="logDistance", exp=3)

    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    info("*** Criando o enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Gera o gráfico 2D da topologia e do movimento (é só remover se não houver interface gráfica)
    net.plotGraph(max_x=140, max_y=100)

    info("*** Configurando a mobilidade\n")
    # ac_method='ssf': a estação se associa ao AP de sinal mais forte
    net.startMobility(time=0, ac_method='ssf')
    # sta1: da célula de ap1 até a célula de ap2, entre t=5 s e t=30 s
    net.mobility(sta1, 'start', time=5, position='30,60,0')
    net.mobility(sta1, 'stop', time=30, position='100,70,0')
    # sta4: da célula de ap2 até a célula de ap1, entre t=15 s e t=45 s
    net.mobility(sta4, 'start', time=15, position='110,40,0')
    net.mobility(sta4, 'stop', time=45, position='40,40,0')
    net.stopMobility(time=50)

    info("*** Construindo a rede\n")
    net.build()

    info("*** Iniciando o controlador e os pontos de acesso\n")
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Abrindo a interface de linha de comando (CLI)\n")
    CLI(net)

    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
