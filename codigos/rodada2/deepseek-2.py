#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Topologia simples Mininet-WiFi:
- 2 estações sem fio (sta1, sta2)
- 1 ponto de acesso (ap1) no canal 1
- 1 controlador SDN padrão (c0)
As estações conectam-se ao ap1 via Wi-Fi.
"""

from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    # Criação do objeto de rede Mininet-WiFi
    net = Mininet_wifi()

    info('*** Criando controlador SDN padrão\n')
    # Controlador SDN (OVSController por padrão)
    c0 = net.addController('c0')

    info('*** Criando ponto de acesso no canal 1\n')
    # Ponto de acesso Wi-Fi operando no canal 1
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='50,50,0')

    info('*** Criando estações sem fio\n')
    # Duas estações Wi-Fi posicionadas próximas ao AP
    sta1 = net.addStation('sta1', position='30,50,0')
    sta2 = net.addStation('sta2', position='70,50,0')

    info('*** Configurando nós sem fio\n')
    # Configura os parâmetros dos nós (IPs, interfaces, etc.)
    net.configureNodes()

    info('*** Adicionando enlaces Wi-Fi\n')
    # Conecta cada estação ao ponto de acesso
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    info('*** Construindo a rede\n')
    # Constrói a topologia (cria interfaces, namespaces, etc.)
    net.build()

    info('*** Iniciando controlador SDN\n')
    # Inicia o controlador
    c0.start()

    info('*** Iniciando ponto de acesso\n')
    # Inicia o AP associado ao controlador c0
    ap1.start([c0])

    info('*** Abrindo CLI do Mininet-WiFi\n')
    # Abre a interface interativa (ex.: sta1 ping -c 3 sta2)
    CLI(net)

    info('*** Encerrando a rede\n')
    # Finaliza todos os nós e limpa o ambiente
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
