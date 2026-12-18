#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Cenário: dois pontos de acesso (ap1, ap2) interligados por enlace cabeado,
cada um com duas estações sem fio associadas, gerenciados pelo controlador c0.
  ap1 (canal 1): sta1, sta2
  ap2 (canal 6): sta3, sta4
Execução: sudo python3 topologia_dois_aps.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador SDN e APs baseados em Open vSwitch
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    # Estações próximas ao ap1 (lado esquerdo do cenário)
    info("*** Criando as estações\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='20,40,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='40,40,0')

    # Estações próximas ao ap2 (lado direito do cenário)
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03',
                          ip='10.0.0.3/8', position='110,40,0')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04',
                          ip='10.0.0.4/8', position='130,40,0')

    # Pontos de acesso em canais distintos e áreas de cobertura separadas
    info("*** Criando os pontos de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='30,50,0', range=30)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g',
                             channel='6', position='120,50,0', range=30)

    # Controlador SDN que gerencia os dois pontos de acesso
    info("*** Criando o controlador\n")
    c0 = net.addController('c0')

    # Modelo de propagação do sinal sem fio
    info("*** Configurando o modelo de propagação\n")
    net.setPropagationModel(model="logDistance", exp=3)

    # Configuração dos nós Wi-Fi
    info("*** Configurando os nós Wi-Fi\n")
    net.configureNodes()

    # Associação Wi-Fi: duas estações em cada ponto de acesso
    info("*** Associando as estações aos pontos de acesso\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    # Enlace cabeado interligando os dois pontos de acesso
    info("*** Criando o enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Construção da rede e inicialização do controlador e dos APs
    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Teste automático de conectividade entre todas as estações
    info("*** Testando a conectividade\n")
    net.pingAll()

    # Interface de linha de comando para testes interativos
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento da rede e liberação dos recursos
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
