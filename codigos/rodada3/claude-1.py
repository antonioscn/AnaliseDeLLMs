#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Cenário: duas estações sem fio (sta1, sta2) associadas a um ponto de
acesso (ap1), gerenciado por um controlador SDN (c0).
Execução: sudo python3 topologia_basica.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador SDN e AP baseado em Open vSwitch
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    # Estações sem fio com IP, MAC e posição fixos (coordenadas x,y,z)
    info("*** Criando as estações\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='30,50,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='70,50,0')

    # Ponto de acesso no padrão 802.11g, canal 1, centralizado entre as estações
    info("*** Criando o ponto de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='50,50,0', range=40)

    # Controlador SDN (OpenFlow) responsável pelas regras de encaminhamento
    info("*** Criando o controlador\n")
    c0 = net.addController('c0')

    # Modelo de propagação do sinal sem fio
    info("*** Configurando o modelo de propagação\n")
    net.setPropagationModel(model="logDistance", exp=3)

    # Configuração dos nós Wi-Fi (interfaces, rádios e parâmetros)
    info("*** Configurando os nós Wi-Fi\n")
    net.configureNodes()

    # Associação das estações ao ponto de acesso via Wi-Fi
    info("*** Associando as estações ao AP\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Construção da rede e inicialização do controlador e do AP
    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])

    # Teste automático de conectividade entre as estações
    info("*** Testando a conectividade entre sta1 e sta2\n")
    net.pingAll()

    # Interface de linha de comando para testes interativos
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento da rede e limpeza dos recursos
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
