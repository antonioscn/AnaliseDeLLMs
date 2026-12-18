#!/usr/bin/python

"""
Simulação Mininet-WiFi: Topologia básica com 2 estações sem fio (sta1, sta2),
1 ponto de acesso (ap1) e 1 controlador SDN ativo (c0).
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Inicializa a instância da rede Mininet-WiFi com controlador e AP padrão
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    info("*** Criando os nós da rede\n")
    # Adiciona as estações sem fio com IPs na mesma sub-rede e posições iniciais
    sta1 = net.addStation('sta1', ip='10.0.0.1/8', position='15,20,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/8', position='35,20,0')

    # Adiciona o ponto de acesso configurado no canal 1, modo 802.11g e alcance de 50m
    ap1 = net.addAccessPoint('ap1', ssid='rede-wifi', mode='g', channel='1',
                             position='25,20,0', range=50)

    # Adiciona o controlador SDN ativo
    c0 = net.addController('c0', controller=Controller, ip='127.0.0.1', port=6633)

    info("*** Configurando o modelo de propagação e os nós Wi-Fi\n")
    # Define o modelo de atenuação de sinal e aplica as configurações dos nós
    net.setPropagationModel(model="logDistance", exp=4)
    net.configureNodes()

    info("*** Criando os enlaces sem fio\n")
    # Estabelece os enlaces entre as estações e o ponto de acesso
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    info("*** Configurando a mobilidade\n")
    # Define o ciclo de mobilidade mantendo as estações dentro da área de cobertura do AP
    net.startMobility(time=0)
    net.mobility(sta1, 'start', time=1, position='15,20,0')
    net.mobility(sta2, 'start', time=1, position='35,20,0')
    net.mobility(sta1, 'stop', time=2, position='15,20,0')
    net.mobility(sta2, 'stop', time=2, position='35,20,0')
    net.stopMobility(time=3)

    info("*** Construindo e iniciando a rede\n")
    # Constrói a topologia e inicia o controlador e o ponto de acesso associado a ele
    net.build()
    c0.start()
    ap1.start([c0])

    info("*** Iniciando a CLI do Mininet-WiFi\n")
    # Abre a interface de linha de comando interativa (ex: sta1 ping sta2)
    CLI(net)

    info("*** Encerrando a rede\n")
    # Finaliza todos os processos e limpa interfaces virtuais
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
