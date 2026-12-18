#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Topologia Mininet-WiFi híbrida com mobilidade:
- 1 controlador SDN padrão (c0)
- 2 pontos de acesso Wi-Fi: ap1 (canal 1) e ap2 (canal 11), interligados
  por um enlace cabeado (Ethernet).
- 6 estações sem fio (sta1..sta6):
    * sta1, sta2, sta3 inicialmente associadas ao ap1;
    * sta4, sta5, sta6 inicialmente associadas ao ap2.
- Endereçamento IP padrão do Mininet-WiFi (10.0.0.0/8).
- Mobilidade: net.startMobility / net.mobility / net.stopMobility.
  * sta1 (ap1) desloca-se para a área de cobertura do ap2;
  * sta4 (ap2) desloca-se para a área de cobertura do ap1;
  * demais estações permanecem em suas posições iniciais.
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

    info('*** Criando pontos de acesso Wi-Fi não interferentes\n')
    # ap1 no canal 1, ap2 no canal 11 (canais não sobrepostos em 2.4 GHz)
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='25,50,0')
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g',
                             channel='11', position='75,50,0')

    info('*** Criando estações sem fio\n')
    # Estações inicialmente próximas ao ap1
    sta1 = net.addStation('sta1', position='15,40,0')
    sta2 = net.addStation('sta2', position='25,40,0')
    sta3 = net.addStation('sta3', position='35,40,0')
    # Estações inicialmente próximas ao ap2
    sta4 = net.addStation('sta4', position='65,60,0')
    sta5 = net.addStation('sta5', position='75,60,0')
    sta6 = net.addStation('sta6', position='85,60,0')

    info('*** Configurando nós sem fio\n')
    # Configura parâmetros dos nós (IPs padrão 10.0.0.x, interfaces, etc.)
    net.configureNodes()

    info('*** Adicionando enlaces Wi-Fi\n')
    # sta1, sta2, sta3 conectadas ao ap1
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap1)
    # sta4, sta5, sta6 conectadas ao ap2
    net.addLink(sta4, ap2)
    net.addLink(sta5, ap2)
    net.addLink(sta6, ap2)

    info('*** Adicionando enlace cabeado entre ap1 e ap2\n')
    # Interliga os dois pontos de acesso via Ethernet
    net.addLink(ap1, ap2)

    info('*** Configurando mobilidade\n')
    # Posições iniciais e finais com tempos distintos de início e parada.
    # sta1: parte da área do ap1 e desloca-se para a área do ap2.
    # sta4: parte da área do ap2 e desloca-se para a área do ap1.
    # Demais estações: posições inicial e final iguais (estacionárias).
    net.startMobility(time=1)
    net.mobility('sta1', position='15,40,0', startTime=2, stopTime=10)
    net.mobility('sta1', position='75,50,0', startTime=10, stopTime=20)
    net.mobility('sta2', position='25,40,0', startTime=2, stopTime=20)
    net.mobility('sta3', position='35,40,0', startTime=2, stopTime=20)
    net.mobility('sta4', position='65,60,0', startTime=2, stopTime=10)
    net.mobility('sta4', position='25,50,0', startTime=10, stopTime=20)
    net.mobility('sta5', position='75,60,0', startTime=2, stopTime=20)
    net.mobility('sta6', position='85,60,0', startTime=2, stopTime=20)

    info('*** Construindo a rede\n')
    # Cria interfaces, namespaces e configura a topologia
    net.build()

    info('*** Iniciando controlador SDN\n')
    c0.start()

    info('*** Iniciando pontos de acesso\n')
    # Ambos os APs associados ao controlador c0
    ap1.start([c0])
    ap2.start([c0])

    info('*** Abrindo CLI do Mininet-WiFi\n')
    # Exemplos de teste no CLI:
    #   sta1 ping -c 3 sta4         -> comunicação inter-AP
    #   sta2 ping -c 3 sta5         -> comunicação intra-AP (ap1/ap2)
    #   Após o handover (tempo >= 10s):
    #   sta1 ping -c 3 sta5         -> comunicação mantida via ap2
    #   sta4 ping -c 3 sta2         -> comunicação mantida via ap1
    CLI(net)

    info('*** Parando mobilidade\n')
    net.stopMobility()

    info('*** Encerrando a rede\n')
    # Finaliza todos os nós e limpa o ambiente
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
