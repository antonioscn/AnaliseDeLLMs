#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cenário Mininet-WiFi híbrido:
- 2 pontos de acesso Wi-Fi (ap1, ap2) interligados por enlace cabeado
- 6 estações sem fio (sta1..sta6) distribuídas entre os APs
- 1 controlador SDN (c0)
- Mobilidade habilitada: as estações podem se mover entre as áreas de cobertura,
  permitindo handover entre ap1 e ap2 e comunicação contínua entre todas as estações.
"""

from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI

def topology():
    """Cria e executa a topologia híbrida com 2 APs, 6 estações móveis e 1 controlador."""

    # Cria a rede Mininet-WiFi
    net = Mininet_wifi()

    # Criação das estações sem fio (3 próximas ao ap1, 3 próximas ao ap2)
    info('*** Criando estações sem fio\n')
    sta1 = net.addStation('sta1', ip='10.0.0.1/24', position='20,50,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/24', position='30,50,0')
    sta3 = net.addStation('sta3', ip='10.0.0.3/24', position='40,50,0')
    sta4 = net.addStation('sta4', ip='10.0.0.4/24', position='70,50,0')
    sta5 = net.addStation('sta5', ip='10.0.0.5/24', position='80,50,0')
    sta6 = net.addStation('sta6', ip='10.0.0.6/24', position='90,50,0')

    # Criação dos pontos de acesso em canais não interferentes (1 e 6)
    info('*** Criando pontos de acesso (ap1 canal 1, ap2 canal 6)\n')
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='35,50,0', range=45)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g',
                             channel='6', position='75,50,0', range=45)

    # Criação do controlador SDN
    info('*** Criando controlador SDN (c0)\n')
    c0 = net.addController('c0', controller=None)

    # Configuração dos nós sem fio (inclui associação inicial via mobilidade)
    info('*** Configurando nós\n')
    net.configureNodes()

    # Interligação dos pontos de acesso por enlace cabeado
    info('*** Adicionando enlace cabeado entre ap1 e ap2\n')
    net.addLink(ap1, ap2)

    # Associação inicial das estações aos APs via Wi-Fi
    info('*** Adicionando enlaces Wi-Fi iniciais\n')
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap1)
    net.addLink(sta4, ap2)
    net.addLink(sta5, ap2)
    net.addLink(sta6, ap2)

    # Construção da rede
    info('*** Construindo a rede\n')
    net.build()

    # Inicialização do controlador
    info('*** Iniciando controlador c0\n')
    c0.start()

    # Inicialização dos pontos de acesso vinculados ao controlador
    info('*** Iniciando pontos de acesso ap1 e ap2\n')
    ap1.start([c0])
    ap2.start([c0])

    # Habilitação da mobilidade (permite handover entre ap1 e ap2)
    info('*** Iniciando mobilidade\n')
    net.startMobility()

    # Movimento inicial das estações (associação inicial estável)
    net.mobility(sta1, 'start', time=1)
    net.mobility(sta2, 'start', time=1)
    net.mobility(sta3, 'start', time=1)
    net.mobility(sta4, 'start', time=1)
    net.mobility(sta5, 'start', time=1)
    net.mobility(sta6, 'start', time=1)

    # Movimento das estações entre as áreas de cobertura (handover)
    info('*** Simulando mobilidade entre APs\n')
    net.mobility(sta1, 'stop', time=5, position='80,50,0')
    net.mobility(sta2, 'stop', time=5, position='85,50,0')
    net.mobility(sta3, 'stop', time=5, position='70,50,0')
    net.mobility(sta4, 'stop', time=5, position='30,50,0')
    net.mobility(sta5, 'stop', time=5, position='25,50,0')
    net.mobility(sta6, 'stop', time=5, position='35,50,0')

    net.stopMobility(time=6)

    # Abertura da CLI para interação
    info('*** Abrindo CLI\n')
    CLI(net)

    # Encerramento da rede
    info('*** Encerrando a rede\n')
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
