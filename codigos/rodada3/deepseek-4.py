#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cenário: Rede Wi-Fi com 2 pontos de acesso (ap1, ap2), 4 estações (sta1-sta4)
e 1 controlador SDN padrão (c0).
- ap1 no canal 1 atende sta1 e sta2
- ap2 no canal 6 atende sta3 e sta4
- ap1 e ap2 interligados por enlace cabeado
- Posições definidas para forçar associação correta das estações
"""

# Importações necessárias
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    """Constrói a topologia com 2 APs, 4 stations, 1 controller e enlace cabeado entre APs."""

    # Criação do objeto de rede Mininet-WiFi
    net = Mininet_wifi()

    info('*** Criando controlador SDN\n')
    # Controlador SDN padrão (c0)
    c0 = net.addController('c0', controller=Controller)

    info('*** Criando pontos de acesso\n')
    # ap1 no canal 1 (não interferente com ap2)
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='30,50,0')
    # ap2 no canal 6 (não interferente com ap1)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g',
                             channel='6', position='70,50,0')

    info('*** Criando estações sem fio\n')
    # Estações próximas ao ap1 (associam-se ao ap1)
    sta1 = net.addStation('sta1', ip='10.0.0.1/24',
                          position='25,40,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/24',
                          position='25,60,0')
    # Estações próximas ao ap2 (associam-se ao ap2)
    sta3 = net.addStation('sta3', ip='10.0.0.3/24',
                          position='75,40,0')
    sta4 = net.addStation('sta4', ip='10.0.0.4/24',
                          position='75,60,0')

    info('*** Configurando nós sem fio\n')
    # Configura os nós (ranges, IPs, etc.)
    net.configureNodes()

    info('*** Adicionando enlaces Wi-Fi\n')
    # Conecta sta1 e sta2 ao ap1
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    # Conecta sta3 e sta4 ao ap2
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    info('*** Adicionando enlace cabeado entre os APs\n')
    # Interliga ap1 e ap2 via enlace cabeado (ethernet)
    net.addLink(ap1, ap2)

    info('*** Construindo a rede\n')
    # Constrói a topologia
    net.build()

    info('*** Iniciando controlador\n')
    # Inicia o controlador SDN
    c0.start()

    info('*** Iniciando pontos de acesso\n')
    # Inicia os pontos de acesso associados ao controlador
    ap1.start([c0])
    ap2.start([c0])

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
