#!/usr/bin/env python3
"""
Topologia Mininet-WiFi com dois APs interligados por cabo:
- ap1 (canal 1) atende sta1 e sta2
- ap2 (canal 6) atende sta3 e sta4
- ap1 <-> ap2 por enlace cabeado
- Controlador SDN padrão (c0)
Execução: sudo python3 topologia_dois_aps_canais.py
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

    # Estações da célula do ap1: posicionadas a até 20 m do ap1
    info("*** Adicionando estações\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='25,40,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='25,60,0')

    # Estações da célula do ap2: posicionadas a até 20 m do ap2
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03',
                          ip='10.0.0.3/8', position='125,40,0')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04',
                          ip='10.0.0.4/8', position='125,60,0')

    # Pontos de acesso em canais não sobrepostos (1 e 6), células separadas
    info("*** Adicionando pontos de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='40,50,0', range=35)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6',
                             position='110,50,0', range=35)

    # Controlador SDN padrão
    info("*** Adicionando controlador\n")
    c0 = net.addController('c0')

    # Configuração dos nós sem fio (rádios, interfaces e parâmetros Wi-Fi)
    info("*** Configurando nós sem fio\n")
    net.configureNodes()

    # Associação Wi-Fi: sta1/sta2 -> ap1 e sta3/sta4 -> ap2
    info("*** Associando estações aos pontos de acesso\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    # Enlace cabeado interligando os pontos de acesso
    info("*** Criando enlace cabeado ap1 <-> ap2\n")
    net.addLink(ap1, ap2)

    # Construção da rede
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador e dos pontos de acesso
    info("*** Iniciando controlador e pontos de acesso\n")
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Interface de linha de comando para testes
    info("*** Executando CLI\n")
    CLI(net)

    # Encerramento da rede
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
