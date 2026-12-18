#!/usr/bin/env python3
"""
Topologia híbrida Mininet-WiFi com mobilidade:
- ap1 (canal 1)  -> associação inicial: sta1, sta2, sta3
- ap2 (canal 11) -> associação inicial: sta4, sta5, sta6
- ap1 <-> ap2 por enlace cabeado
- sta3 desloca-se da célula do ap1 para a do ap2 (t = 5 s a 40 s)
- sta4 desloca-se da célula do ap2 para a do ap1 (t = 15 s a 55 s)
- Controlador SDN padrão (c0)
- Endereçamento IP padrão do Mininet-WiFi (sta1 = 10.0.0.1 ... sta6 = 10.0.0.6)
Execução: sudo python3 topologia_hibrida_mobilidade.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador padrão e APs baseados em Open vSwitch
    info("*** Criando a rede\n")
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    # Estações da célula do ap1 (IPs atribuídos automaticamente)
    info("*** Adicionando estações\n")
    sta1 = net.addStation('sta1', position='15,40,0')
    sta2 = net.addStation('sta2', position='15,60,0')
    sta3 = net.addStation('sta3')  # móvel: posição definida na mobilidade

    # Estações da célula do ap2 (IPs atribuídos automaticamente)
    sta4 = net.addStation('sta4')  # móvel: posição definida na mobilidade
    sta5 = net.addStation('sta5', position='105,40,0')
    sta6 = net.addStation('sta6', position='105,60,0')

    # Pontos de acesso: ap1 no canal 1, ap2 no canal 11 (não sobrepostos)
    # Cobertura: ap1 de x=-10 a 70, ap2 de x=50 a 130 (sobreposição 50-70)
    info("*** Adicionando pontos de acesso\n")
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='30,50,0', range=40)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='11',
                             position='90,50,0', range=40)

    # Controlador SDN padrão
    info("*** Adicionando controlador\n")
    c0 = net.addController('c0')

    # Configuração dos nós sem fio
    info("*** Configurando nós sem fio\n")
    net.configureNodes()

    # Enlace cabeado interligando os pontos de acesso
    info("*** Criando enlace cabeado ap1 <-> ap2\n")
    net.addLink(ap1, ap2)

    # Mobilidade com handover pelo sinal mais forte (Strongest Signal First)
    info("*** Configurando mobilidade\n")
    net.startMobility(time=0, ac_method='ssf')

    # sta3: inicia na célula do ap1 e termina na célula do ap2
    net.mobility(sta3, 'start', time=5, position='25,30,0')
    net.mobility(sta3, 'stop', time=40, position='100,30,0')

    # sta4: inicia na célula do ap2 e termina na célula do ap1
    net.mobility(sta4, 'start', time=15, position='95,70,0')
    net.mobility(sta4, 'stop', time=55, position='20,70,0')

    # Encerramento do período de mobilidade
    net.stopMobility(time=60)

    # Construção da rede
    info("*** Construindo a rede\n")
    net.build()

    # Inicialização do controlador e dos pontos de acesso
    info("*** Iniciando controlador e pontos de acesso\n")
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Interface de linha de comando (mobilidade ocorre em segundo plano)
    info("*** Executando CLI\n")
    CLI(net)

    # Encerramento da rede
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
