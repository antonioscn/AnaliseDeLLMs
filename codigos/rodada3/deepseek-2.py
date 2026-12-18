#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Topologia simples Mininet-WiFi:
- 2 estações sem fio (sta1, sta2)
- 1 ponto de acesso (ap1) no canal 1
- 1 controlador SDN padrão (c0)
As estações conectam-se ao ap1 via Wi-Fi.
"""

# Importações necessárias
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    """Constrói a topologia com 2 stations, 1 AP e 1 controller."""

    # Criação do objeto de rede Mininet-WiFi
    net = Mininet_wifi()

    info('*** Criando controlador SDN\n')
    # Controlador SDN padrão (c0)
    c0 = net.addController('c0', controller=Controller)

    info('*** Criando ponto de acesso\n')
    # Ponto de acesso ap1 operando no canal 1
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='50,50,0')

    info('*** Criando estações sem fio\n')
    # Estação sta1
    sta1 = net.addStation('sta1', ip='10.0.0.1/24',
                          position='40,50,0')
    # Estação sta2
    sta2 = net.addStation('sta2', ip='10.0.0.2/24',
                          position='60,50,0')

    info('*** Configurando nós sem fio\n')
    # Configura os nós (ranges, IPs, etc.)
    net.configureNodes()

    info('*** Adicionando enlaces Wi-Fi\n')
    # Conecta as estações ao ponto de acesso
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    info('*** Construindo a rede\n')
    # Constrói a topologia
    net.build()

    info('*** Iniciando controlador\n')
    # Inicia o controlador SDN
    c0.start()

    info('*** Iniciando ponto de acesso\n')
    # Inicia o ponto de acesso associado ao controlador
    ap1.start([c0])

    info('*** Abrindo CLI\n')
    # Abre a interface de linha de comando do Mininet-WiFi
    CLI(net)

    info('*** Encerrando rede\n')
    # Encerra a rede completamente
    net.stop()


if __name__ == '__main__':
    # Define o nível de log
    setLogLevel('info')
    # Executa a topologia
    topology()
