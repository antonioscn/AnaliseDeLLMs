#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Topologia Mininet-WiFi simples:
- 2 estações sem fio (sta1, sta2)
- 1 ponto de acesso (ap1) no canal 1
- 1 controlador SDN padrão (c0)
As estações se conectam ao AP via Wi-Fi.
"""

from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI

def topology():
    """Cria e executa a topologia Wi-Fi simples."""

    # Cria a rede Mininet-WiFi
    net = Mininet_wifi(autoSetMacs=True)

    # Criação das estações sem fio
    info('*** Criando estações sem fio\n')
    sta1 = net.addStation('sta1', ip='10.0.0.1/24', position='40,50,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/24', position='60,50,0')

    # Criação do ponto de acesso no canal 1
    info('*** Criando ponto de acesso\n')
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='50,50,0', range=60)

    # Criação do controlador SDN padrão
    info('*** Criando controlador SDN\n')
    c0 = net.addController('c0', controller=None)

    # Configuração dos nós sem fio
    info('*** Configurando nós\n')
    net.configureNodes()

    # Construção da rede
    info('*** Construindo a rede\n')
    net.build()

    # Inicialização do controlador
    info('*** Iniciando controlador c0\n')
    c0.start()

    # Inicialização do ponto de acesso vinculado ao controlador
    info('*** Iniciando ponto de acesso ap1\n')
    ap1.start([c0])

    # Abertura da CLI para interação
    info('*** Abrindo CLI\n')
    CLI(net)

    # Encerramento da rede
    info('*** Encerrando a rede\n')
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
