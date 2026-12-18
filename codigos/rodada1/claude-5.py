#!/usr/bin/env python3
"""
Rede híbrida Mininet-WiFi com mobilidade e handover:
- 2 pontos de acesso (ap1, ap2) interligados por enlace cabeado
- 6 estações sem fio:
    sta1, sta2 -> fixas na célula do ap1
    sta3, sta4 -> fixas na célula do ap2
    sta5       -> move-se da célula do ap1 para a do ap2
    sta6       -> move-se da célula do ap2 para a do ap1
- 1 controlador SDN padrão (c0)
Execução: sudo python3 rede_hibrida_mobilidade.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador padrão e APs baseados em Open vSwitch
    info("*** Criando a rede\n")
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    # Estações fixas da célula do ap1
    info("*** Adicionando estações\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='15,40,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='15,60,0')

    # Estações fixas da célula do ap2
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03',
                          ip='10.0.0.3/8', position='105,40,0')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04',
                          ip='10.0.0.4/8', position='105,60,0')

    # Estações móveis (a posição inicial é definida na mobilidade)
    sta5 = net.addStation('sta5', mac='00:00:00:00:00:05',
                          ip='10.0.0.5/8')
    sta6 = net.addStation('sta6', mac='00:00:00:00:00:06',
                          ip='10.0.0.6/8')

    # Pontos de acesso em canais não sobrepostos, com zona de sobreposição
    # entre x=50 e x=70 para permitir o handover
    info("*** Adicionando pontos de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='30,50,0', range=40)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6',
                             position='90,50,0', range=40)

    # Controlador SDN padrão
    info("*** Adicionando controlador\n")
    c0 = net.addController('c0')

    # Configuração dos nós sem fio
    info("*** Configurando nós sem fio\n")
    net.configureNodes()

    # Enlace cabeado interligando os pontos de acesso (backbone)
    info("*** Criando enlace cabeado ap1 <-> ap2\n")
    net.addLink(ap1, ap2)

    # Mobilidade: 'ssf' (Strongest Signal First) troca de AP pelo sinal
    # mais forte, garantindo o handover entre as células
    info("*** Configurando mobilidade\n")
    net.startMobility(time=0, ac_method='ssf')

    # sta5: atravessa da célula do ap1 para a do ap2 entre 1 s e 60 s
    net.mobility(sta5, 'start', time=1, position='20,50,0')
    net.mobility(sta5, 'stop', time=60, position='100,50,0')

    # sta6: atravessa da célula do ap2 para a do ap1 entre 1 s e 60 s
    net.mobility(sta6, 'start', time=1, position='100,30,0')
    net.mobility(sta6, 'stop', time=60, position='20,30,0')

    # Fim do período de mobilidade
    net.stopMobility(time=60)

    # Construção da rede
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador e dos pontos de acesso
    info("*** Iniciando controlador e pontos de acesso\n")
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Interface de linha de comando (a mobilidade ocorre em segundo plano)
    info("*** Executando CLI\n")
    CLI(net)

    # Encerramento da rede
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
