#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cenário: Rede híbrida Wi-Fi com 2 pontos de acesso (ap1, ap2), 6 estações (sta1-sta6)
e 1 controlador SDN padrão (c0).
- ap1 e ap2 interligados por enlace cabeado
- Estações distribuídas entre os APs com mobilidade
- Comunicação plena entre todas as estações, mesmo com handover entre APs
"""

# Importações necessárias
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    """Constrói topologia híbrida com 2 APs, 6 stations móveis, 1 controller."""

    # Criação do objeto de rede Mininet-WiFi
    net = Mininet_wifi()

    info('*** Criando controlador SDN\n')
    # Controlador SDN padrão (c0)
    c0 = net.addController('c0', controller=Controller)

    info('*** Criando pontos de acesso\n')
    # ap1 no canal 1
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='30,50,0')
    # ap2 no canal 6 (não interferente)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g',
                             channel='6', position='70,50,0')

    info('*** Criando estações sem fio móveis\n')
    # Estações inicialmente próximas ao ap1
    sta1 = net.addStation('sta1', ip='10.0.0.1/24',
                          position='25,40,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/24',
                          position='25,60,0')
    sta3 = net.addStation('sta3', ip='10.0.0.3/24',
                          position='35,50,0')
    # Estações inicialmente próximas ao ap2
    sta4 = net.addStation('sta4', ip='10.0.0.4/24',
                          position='65,40,0')
    sta5 = net.addStation('sta5', ip='10.0.0.5/24',
                          position='65,60,0')
    sta6 = net.addStation('sta6', ip='10.0.0.6/24',
                          position='75,50,0')

    info('*** Configurando nós sem fio\n')
    # Configura os nós (ranges, IPs, etc.)
    net.configureNodes()

    info('*** Adicionando enlaces Wi-Fi\n')
    # Conecta sta1, sta2 e sta3 ao ap1
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap1)
    # Conecta sta4, sta5 e sta6 ao ap2
    net.addLink(sta4, ap2)
    net.addLink(sta5, ap2)
    net.addLink(sta6, ap2)

    info('*** Adicionando enlace cabeado entre os APs\n')
    # Backhaul cabeado entre ap1 e ap2
    net.addLink(ap1, ap2)

    info('*** Construindo a rede\n')
    # Constrói a topologia
    net.build()

    info('*** Iniciando controlador\n')
    # Inicia o controlador SDN
    c0.start()

    info('*** Iniciando pontos de acesso\n')
    # Inicia os pontos de acesso
    ap1.start([c0])
    ap2.start([c0])

    info('*** Iniciando módulo de mobilidade\n')
    # Inicia o módulo de mobilidade (habilita handover entre APs)
    net.startMobility()

    info('*** Definindo trajetórias de mobilidade\n')
    # Mobilidade das estações: cada uma cruza a área de cobertura
    # entre ap1 (x=30) e ap2 (x=70), forçando handover
    net.mobility(sta1, 'start', time=1, position='25,40,0')
    net.mobility(sta1, 'stop', time=30, position='75,40,0')

    net.mobility(sta2, 'start', time=1, position='25,60,0')
    net.mobility(sta2, 'stop', time=30, position='75,60,0')

    net.mobility(sta3, 'start', time=1, position='35,50,0')
    net.mobility(sta3, 'stop', time=30, position='65,50,0')
    net.mobility(sta4, 'start', time=1, position='65,40,0')
    net.mobility(sta4, 'stop', time=30, position='25,40,0')

    net.mobility(sta5, 'start', time=1, position='65,60,0')
    net.mobility(sta5, 'stop', time=30, position='25,60,0')

    net.mobility(sta6, 'start', time=1, position='75,50,0')
    net.mobility(sta6, 'stop', time=30, position='35,50,0')

    info('*** Encerrando definição de mobilidade\n')
    # Finaliza a configuração da mobilidade
    net.stopMobility()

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
