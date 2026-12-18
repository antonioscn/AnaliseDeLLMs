#!/usr/bin/env python3
"""
Rede híbrida (sem fio + cabeada) com mobilidade no Mininet-WiFi:
- Dois pontos de acesso (ap1 e ap2), interligados por um enlace cabeado
- Seis estações: sta1, sta2 e sta3 começam em ap1; sta4, sta5 e sta6 em ap2
- sta1 vai de ap1 para ap2 e sta4 faz o caminho inverso (handover)
- Controlador SDN: c0
Execução: sudo python3 rede_hibrida_mobilidade.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador SDN e APs baseados em Open vSwitch
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    info("*** Criando as estações sem fio\n")
    # Estações que começam na célula de ap1
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8',
                          position='30,40,0')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', ip='10.0.0.3/8',
                          position='40,30,0')
    # Estações que começam na célula de ap2
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', ip='10.0.0.4/8')
    sta5 = net.addStation('sta5', mac='00:00:00:00:00:05', ip='10.0.0.5/8',
                          position='110,60,0')
    sta6 = net.addStation('sta6', mac='00:00:00:00:00:06', ip='10.0.0.6/8',
                          position='100,30,0')

    info("*** Criando os pontos de acesso (canais 1 e 6, coberturas sobrepostas)\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='40,50,0', range=35)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6',
                             position='100,50,0', range=35)

    info("*** Criando o controlador SDN\n")
    # Fluxos com tempo de inatividade curto (5 s): depois de um handover,
    # o controlador reaprende mais rápido onde está cada estação
    c0 = net.addController('c0', cargs='-v ptcp:%d --max-idle=5')

    # Modelo de propagação do sinal sem fio
    net.setPropagationModel(model="logDistance", exp=3)

    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    info("*** Criando o enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Gera o gráfico 2D da topologia e do movimento (é só remover se não houver interface gráfica)
    net.plotGraph(max_x=140, max_y=100)

    info("*** Configurando a mobilidade das estações\n")
    # ac_method='ssf': a estação se associa ao AP de sinal mais forte
    net.startMobility(time=0, ac_method='ssf')
    # sta1 sai da célula de ap1 e vai para a célula de ap2
    net.mobility(sta1, 'start', time=10, position='30,60,0')
    net.mobility(sta1, 'stop', time=40, position='100,70,0')
    # sta4 sai da célula de ap2 e vai para a célula de ap1
    net.mobility(sta4, 'start', time=10, position='110,40,0')
    net.mobility(sta4, 'stop', time=40, position='40,40,0')
    net.stopMobility(time=45)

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
