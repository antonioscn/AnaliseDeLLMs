#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Topologia híbrida com mobilidade entre dois APs:
  ap1 (canal 1,  x=50)  -> sta1, sta2, sta3*
  ap2 (canal 11, x=130) -> sta4*, sta5, sta6
  ap1 <--- enlace cabeado ---> ap2
  (*) sta3: ap1 -> ap2, de t=5s a t=25s
      sta4: ap2 -> ap1, de t=20s a t=45s
IPs padrão do Mininet-WiFi: sta1=10.0.0.1/8 ... sta6=10.0.0.6/8
Execução: sudo python3 topologia_hibrida_mobilidade.py
"""

from mininet.node import OVSController
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador SDN e APs baseados em Open vSwitch
    net = Mininet_wifi(controller=OVSController, accessPoint=OVSKernelAP)

    # Estações na célula do ap1 (IP e MAC atribuídos automaticamente)
    info("*** Criando as estações\n")
    sta1 = net.addStation('sta1', position='40,60,0')
    sta2 = net.addStation('sta2', position='50,30,0')
    sta3 = net.addStation('sta3', position='60,60,0')

    # Estações na célula do ap2
    sta4 = net.addStation('sta4', position='120,60,0')
    sta5 = net.addStation('sta5', position='130,30,0')
    sta6 = net.addStation('sta6', position='140,60,0')

    # APs com mesmo SSID (roaming), canais 1 e 11 e leve sobreposição
    # de cobertura (x entre 85 e 95) para permitir o handover
    info("*** Criando os pontos de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='rede-hibrida', mode='g',
                             channel='1', position='50,50,0', range=45)
    ap2 = net.addAccessPoint('ap2', ssid='rede-hibrida', mode='g',
                             channel='11', position='130,50,0', range=45)

    # Controlador SDN padrão do Open vSwitch; os fluxos usam a ação NORMAL
    # para que o aprendizado de MAC acompanhe as estações após o handover
    info("*** Criando o controlador\n")
    c0 = net.addController('c0', cargs='--normal --max-idle=10 ptcp:%d')

    # Configuração dos nós sem fio
    info("*** Configurando os nós Wi-Fi\n")
    net.configureNodes()

    # Enlace cabeado entre os pontos de acesso
    info("*** Criando o enlace cabeado ap1 <-> ap2\n")
    net.addLink(ap1, ap2)

    # Mobilidade com associação ao AP de sinal mais forte (ssf)
    info("*** Configurando a mobilidade\n")
    net.startMobility(time=0, ac_method='ssf')

    # sta3: da célula do ap1 até a célula do ap2
    net.mobility(sta3, 'start', time=5, position='60,60,0')
    net.mobility(sta3, 'stop', time=25, position='145,70,0')

    # sta4: da célula do ap2 até a célula do ap1
    net.mobility(sta4, 'start', time=20, position='120,60,0')
    net.mobility(sta4, 'stop', time=45, position='35,70,0')

    net.stopMobility(time=50)

    # Construção da rede
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador e dos pontos de acesso
    info("*** Iniciando o controlador e os pontos de acesso\n")
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Interface de linha de comando (mobilidade ocorre em segundo plano)
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento da rede
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
