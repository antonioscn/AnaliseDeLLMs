#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cenário Mininet-WiFi:
- 2 pontos de acesso Wi-Fi (ap1 no canal 1, ap2 no canal 6) interligados por enlace cabeado
- 4 estações sem fio: sta1 e sta2 associadas ao ap1; sta3 e sta4 associadas ao ap2
- 1 controlador SDN padrão (c0)
Posições definidas para garantir a associação correta de cada estação ao seu AP.
"""

from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI

def topology():
    """Cria e executa a topologia com 2 APs não interferentes, 4 estações e 1 controlador."""

    # Cria a rede Mininet-WiFi
    net = Mininet_wifi()

    # Criação das estações sem fio com posições próximas ao AP correspondente
    info('*** Criando estações sem fio\n')
    sta1 = net.addStation('sta1', ip='10.0.0.1/24', position='30,50,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/24', position='40,50,0')
    sta3 = net.addStation('sta3', ip='10.0.0.3/24', position='70,50,0')
    sta4 = net.addStation('sta4', ip='10.0.0.4/24', position='80,50,0')

    # Criação dos pontos de acesso em canais não interferentes (1 e 6)
    info('*** Criando pontos de acesso (ap1 canal 1, ap2 canal 6)\n')
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='35,50,0', range=45)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g',
                             channel='6', position='75,50,0', range=45)

    # Criação do controlador SDN padrão
    info('*** Criando controlador SDN (c0)\n')
    c0 = net.addController('c0', controller=None)

    # Configuração dos nós sem fio
    info('*** Configurando nós\n')
    net.configureNodes()

    # Associação das estações aos respectivos APs via Wi-Fi
    info('*** Adicionando enlaces Wi-Fi (sta1,sta2 -> ap1; sta3,sta4 -> ap2)\n')
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    # Interligação dos pontos de acesso por enlace cabeado
    info('*** Adicionando enlace cabeado entre ap1 e ap2\n')
    net.addLink(ap1, ap2)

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

    # Abertura da CLI para interação
    info('*** Abrindo CLI\n')
    CLI(net)

    # Encerramento da rede
    info('*** Encerrando a rede\n')
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
