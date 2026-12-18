#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cenário: Rede Wi-Fi simples com 2 estações, 1 ponto de acesso e 1 controlador SDN.
As estações se conectam ao AP via Wi-Fi e comunicam-se entre si.
"""

# Importações necessárias do Mininet-WiFi
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    """Cria a topologia: 2 stations, 1 access point, 1 controller."""

    # Criação do objeto de rede Mininet-WiFi
    net = Mininet_wifi()

    info('*** Criando controlador SDN\n')
    # Controlador SDN ativo (c0)
    c0 = net.addController('c0', controller=Controller)

    info('*** Criando ponto de acesso\n')
    # Ponto de acesso Wi-Fi (ap1)
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='50,50,0')

    info('*** Criando estações\n')
    # Duas estações sem fio (sta1 e sta2)
    sta1 = net.addStation('sta1', ip='10.0.0.1/24',
                          position='40,50,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/24',
                          position='60,50,0')

    info('*** Configurando nós\n')
    # Configuração dos nós (define ranges, IPs, etc.)
    net.configureNodes()

    info('*** Adicionando enlaces Wi-Fi\n')
    # Conecta as duas estações ao ponto de acesso
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    info('*** Construindo a rede\n')
    # Constrói a topologia
    net.build()

    info('*** Iniciando controlador\n')
    # Inicia o controlador SDN
    c0.start()

    info('*** Iniciando ponto de acesso\n')
    # Inicia o ponto de acesso
    ap1.start([c0])

    info('*** Iniciando mobilidade\n')
    # Inicia o módulo de mobilidade
    net.startMobility()

    # Abre a CLI interativa do Mininet-WiFi
    info('*** Abrindo CLI\n')
    CLI(net)

    info('*** Parando mobilidade\n')
    # Encerra o módulo de mobilidade
    net.stopMobility()

    info('*** Parando rede\n')
    # Encerra a rede completamente
    net.stop()


if __name__ == '__main__':
    # Define o nível de log para exibir informações
    setLogLevel('info')
    # Executa a construção da topologia
    topology()
