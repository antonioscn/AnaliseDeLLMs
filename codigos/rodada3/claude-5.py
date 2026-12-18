#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Rede híbrida com mobilidade e handover:
  ap1 (canal 1, x=50)  -> sta1*, sta2, sta3
  ap2 (canal 6, x=130) -> sta4, sta5, sta6*
  ap1 <--- enlace cabeado ---> ap2
  (*) sta1 se desloca de ap1 para ap2 (t=10s a t=30s)
      sta6 se desloca de ap2 para ap1 (t=15s a t=40s)
Execução: sudo python3 rede_hibrida_mobilidade.py
"""

from mininet.node import OVSController
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador SDN e APs baseados em Open vSwitch
    net = Mininet_wifi(controller=OVSController, accessPoint=OVSKernelAP)

    # Estações inicialmente na célula do ap1 (sta1 é móvel)
    info("*** Criando as estações\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='40,60,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='50,30,0')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03',
                          ip='10.0.0.3/8', position='60,60,0')

    # Estações inicialmente na célula do ap2 (sta6 é móvel)
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04',
                          ip='10.0.0.4/8', position='120,60,0')
    sta5 = net.addStation('sta5', mac='00:00:00:00:00:05',
                          ip='10.0.0.5/8', position='130,30,0')
    sta6 = net.addStation('sta6', mac='00:00:00:00:00:06',
                          ip='10.0.0.6/8', position='140,60,0')

    # APs com o mesmo SSID (roaming), canais não sobrepostos e
    # pequena sobreposição de cobertura (x entre 85 e 95) para o handover
    info("*** Criando os pontos de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='rede-hibrida', mode='g',
                             channel='1', position='50,50,0', range=45)
    ap2 = net.addAccessPoint('ap2', ssid='rede-hibrida', mode='g',
                             channel='6', position='130,50,0', range=45)

    # Controlador SDN ativo: instala fluxos com ação NORMAL para que o
    # aprendizado de MAC acompanhe a estação após a troca de AP
    info("*** Criando o controlador\n")
    c0 = net.addController('c0', cargs='--normal --max-idle=10 ptcp:%d')

    # Configuração dos nós sem fio
    info("*** Configurando os nós Wi-Fi\n")
    net.configureNodes()

    # Enlace cabeado interligando os pontos de acesso (backbone)
    info("*** Criando o enlace cabeado ap1 <-> ap2\n")
    net.addLink(ap1, ap2)

    # Mobilidade: associação automática ao AP de sinal mais forte (ssf)
    info("*** Configurando a mobilidade\n")
    net.startMobility(time=0, ac_method='ssf')

    # sta1 atravessa da célula do ap1 para a do ap2
    net.mobility(sta1, 'start', time=10, position='40,60,0')
    net.mobility(sta1, 'stop', time=30, position='140,70,0')

    # sta6 atravessa da célula do ap2 para a do ap1
    net.mobility(sta6, 'start', time=15, position='140,60,0')
    net.mobility(sta6, 'stop', time=40, position='40,70,0')

    net.stopMobility(time=45)

    # Construção da rede e inicialização do controlador e dos APs
    info("*** Construindo a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Interface de linha de comando (a mobilidade ocorre em segundo plano)
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento da rede
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
