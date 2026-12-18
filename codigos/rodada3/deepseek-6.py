#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cenário: Topologia híbrida Wi-Fi com 2 APs (ap1, ap2), 6 estações (sta1-sta6)
e 1 controlador SDN padrão (c0).
- ap1 no canal 1, ap2 no canal 11 (não interferentes)
- ap1 e ap2 interligados por enlace cabeado
- sta1-sta3 inicialmente em ap1; sta4-sta6 inicialmente em ap2
- Mobilidade: ao menos uma estação de cada AP migra para a área do outro AP
- Endereçamento IP padrão do Mininet-WiFi (10.0.0.x/8)
"""

# Importações necessárias
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    """Constrói topologia híbrida com 2 APs, 6 stations móveis e 1 controller."""

    # Criação do objeto de rede Mininet-WiFi
    net = Mininet_wifi()

    info('*** Criando controlador SDN\n')
    # Controlador SDN padrão (c0)
    c0 = net.addController('c0', controller=Controller)

    info('*** Criando pontos de acesso\n')
    # ap1 no canal 1
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='30,50,0')
    # ap2 no canal 11 (não interferente com ap1)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g',
                             channel='11', position='70,50,0')

    info('*** Criando estações sem fio com IP padrão do Mininet-WiFi\n')
    # Estações inicialmente na área de cobertura do ap1
    sta1 = net.addStation('sta1', position='25,40,0')
    sta2 = net.addStation('sta2', position='25,60,0')
    sta3 = net.addStation('sta3', position='35,50,0')
    # Estações inicialmente na área de cobertura do ap2
    sta4 = net.addStation('sta4', position='65,40,0')
    sta5 = net.addStation('sta5', position='65,60,0')
    sta6 = net.addStation('sta6', position='75,50,0')

    info('*** Configurando nós sem fio\n')
    # Configura os nós (ranges, IPs padrão, etc.)
    net.configureNodes()

    info('*** Adicionando enlaces Wi-Fi\n')
    # Associação inicial: sta1-sta3 ao ap1
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap1)
    # Associação inicial: sta4-sta6 ao ap2
    net.addLink(sta4, ap2)
    net.addLink(sta5, ap2)
    net.addLink(sta6, ap2)

    info('*** Adicionando enlace cabeado entre os APs\n')
    # Backhaul cabeado entre ap1 e ap2
    net.addLink(ap1, ap2)

    info('*** Iniciando módulo de mobilidade\n')
    # Ativa o módulo de mobilidade antes do build
    net.startMobility()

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

    info('*** Definindo trajetórias de mobilidade\n')
    # sta1 migra de ap1 para a área de ap2 (handover ap1 -> ap2)
    net.mobility(sta1, 'start', time=5, position='25,40,0')
    net.mobility(sta1, 'stop', time=25, position='75,40,0')

    # sta4 migra de ap2 para a área de ap1 (handover ap2 -> ap1)
    net.mobility(sta4, 'start', time=10, position='65,40,0')
    net.mobility(sta4, 'stop', time=30, position='25,40,0')

    # sta2 permanece na área do ap1 (referência estática)
    net.mobility(sta2, 'start', time=1, position='25,60,0')
    net.mobility(sta2, 'stop', time=1, position='25,60,0')

    # sta3 permanece na área do ap1 (referência estática)
    net.mobility(sta3, 'start', time=1, position='35,50,0')
    net.mobility(sta3, 'stop', time=1, position='35,50,0')

    # sta5 permanece na área do ap2 (referência estática)
    net.mobility(sta5, 'start', time=1, position='65,60,0')
    net.mobility(sta5, 'stop', time=1, position='65,60,0')

    # sta6 permanece na área do ap2 (referência estática)
    net.mobility(sta6, 'start', time=1, position='75,50,0')
    net.mobility(sta6, 'stop', time=1, position='75,50,0')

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
