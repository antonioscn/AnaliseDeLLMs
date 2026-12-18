#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cenário Mininet-WiFi híbrido com mobilidade:
- 2 pontos de acesso Wi-Fi (ap1 canal 1, ap2 canal 11) interligados por enlace cabeado
- 6 estações sem fio (sta1..sta6) com endereçamento IP padrão do Mininet-WiFi
- 1 controlador SDN padrão (c0)
- Associação inicial equilibrada: sta1..sta3 em ap1; sta4..sta6 em ap2
- Mobilidade: ao menos uma estação de ap1 migra para a cobertura de ap2
  e ao menos uma estação de ap2 migra para a cobertura de ap1 (handover).
"""

from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI

def topology():
    """Cria e executa a topologia híbrida com mobilidade entre APs."""

    # Cria a rede Mininet-WiFi
    net = Mininet_wifi()

    # Criação das estações sem fio com endereçamento IP padrão (sem IP fixo)
    # Posições iniciais: sta1..sta3 próximas ao ap1; sta4..sta6 próximas ao ap2
    info('*** Criando estações sem fio\n')
    sta1 = net.addStation('sta1', position='20,50,0')
    sta2 = net.addStation('sta2', position='30,50,0')
    sta3 = net.addStation('sta3', position='40,50,0')
    sta4 = net.addStation('sta4', position='70,50,0')
    sta5 = net.addStation('sta5', position='80,50,0')
    sta6 = net.addStation('sta6', position='90,50,0')

    # Criação dos pontos de acesso (canais não interferentes: 1 e 11)
    info('*** Criando pontos de acesso (ap1 canal 1, ap2 canal 11)\n')
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g',
                             channel='1', position='35,50,0', range=45)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g',
                             channel='11', position='75,50,0', range=45)

    # Criação do controlador SDN padrão
    info('*** Criando controlador SDN (c0)\n')
    c0 = net.addController('c0', controller=None)

    # Configuração dos nós sem fio
    info('*** Configurando nós\n')
    net.configureNodes()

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

    # Configuração da mobilidade
    info('*** Iniciando mobilidade\n')
    net.startMobility()

    # Definição das posições iniciais com tempos distintos de início
    net.mobility(sta1, 'start', time=1, position='20,50,0')
    net.mobility(sta2, 'start', time=1, position='30,50,0')
    net.mobility(sta3, 'start', time=1, position='40,50,0')
    net.mobility(sta4, 'start', time=1, position='70,50,0')
    net.mobility(sta5, 'start', time=1, position='80,50,0')
    net.mobility(sta6, 'start', time=1, position='90,50,0')

    # Movimento das estações com tempos distintos de parada:
    # - sta1 (ap1) desloca-se para a área de cobertura de ap2
    # - sta4 (ap2) desloca-se para a área de cobertura de ap1
    # - demais estações permanecem em suas respectivas áreas
    info('*** Simulando mobilidade entre APs (handover)\n')
    net.mobility(sta1, 'stop', time=6, position='75,50,0')   # ap1 -> ap2
    net.mobility(sta2, 'stop', time=8, position='30,50,0')   # permanece em ap1
    net.mobility(sta3, 'stop', time=10, position='40,50,0')  # permanece em ap1
    net.mobility(sta4, 'stop', time=12, position='35,50,0')  # ap2 -> ap1
    net.mobility(sta5, 'stop', time=14, position='80,50,0')  # permanece em ap2
    net.mobility(sta6, 'stop', time=16, position='90,50,0')  # permanece em ap2

    # Encerramento das movimentações no tempo definido
    net.stopMobility(time=17)

    # Abertura da CLI para interação
    info('*** Abrindo CLI\n')
    CLI(net)

    # Encerramento da rede
    info('*** Encerrando a rede\n')
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
