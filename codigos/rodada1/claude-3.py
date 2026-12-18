#!/usr/bin/env python3
"""
Topologia Mininet-WiFi com dois APs interligados:
- 4 estações sem fio (sta1, sta2 -> ap1 | sta3, sta4 -> ap2)
- 2 pontos de acesso (ap1, ap2) ligados por enlace cabeado
- 1 controlador SDN (c0)
Execução: sudo python3 topologia_dois_aps.py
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

    # Estações da célula do ap1 (lado esquerdo)
    info("*** Adicionando estações\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='20,40,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='20,60,0')

    # Estações da célula do ap2 (lado direito)
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03',
                          ip='10.0.0.3/8', position='130,40,0')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04',
                          ip='10.0.0.4/8', position='130,60,0')

    # Pontos de acesso em canais distintos para evitar interferência
    info("*** Adicionando pontos de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='40,50,0', range=35)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6',
                             position='110,50,0', range=35)

    # Controlador SDN
    info("*** Adicionando controlador\n")
    c0 = net.addController('c0')

    # Configuração dos nós sem fio
    info("*** Configurando nós sem fio\n")
    net.configureNodes()

    # Enlaces Wi-Fi: duas estações por ponto de acesso
    info("*** Criando enlaces Wi-Fi\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    # Enlace cabeado interligando os dois pontos de acesso
    info("*** Criando enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Construção da rede
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador e dos pontos de acesso
    info("*** Iniciando controlador e pontos de acesso\n")
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Teste de conectividade entre todas as estações
    info("*** Testando conectividade\n")
    net.pingAll()

    # Interface de linha de comando para testes manuais
    info("*** Executando CLI\n")
    CLI(net)

    # Encerramento da rede
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
