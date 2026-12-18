#!/usr/bin/env python3
"""
Topologia no Mininet-WiFi:
- Dois pontos de acesso (ap1 e ap2), interligados por um enlace cabeado
- Quatro estações sem fio: sta1 e sta2 em ap1, sta3 e sta4 em ap2
- Um controlador SDN: c0
Execução: sudo python3 topologia_2ap_4sta.py
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Criação da rede com controlador SDN e APs baseados em Open vSwitch
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    info("*** Criando as estações sem fio\n")
    # Estações de ap1 (lado esquerdo)
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01',
                          ip='10.0.0.1/8', position='20,60,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02',
                          ip='10.0.0.2/8', position='20,40,0')
    # Estações de ap2 (lado direito)
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03',
                          ip='10.0.0.3/8', position='100,60,0')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04',
                          ip='10.0.0.4/8', position='100,40,0')

    info("*** Criando os pontos de acesso\n")
    # Canais diferentes (1 e 6) evitam interferência entre as células
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='30,50,0', range=30)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6',
                             position='90,50,0', range=30)

    info("*** Criando o controlador SDN\n")
    c0 = net.addController('c0')

    # Modelo de propagação do sinal sem fio
    net.setPropagationModel(model="logDistance", exp=3)

    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    info("*** Associando as estações aos pontos de acesso (Wi-Fi)\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    info("*** Criando o enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Gera o gráfico 2D da topologia (é só remover se não houver interface gráfica)
    net.plotGraph(max_x=120, max_y=100)

    info("*** Construindo a rede\n")
    net.build()

    info("*** Iniciando o controlador e os pontos de acesso\n")
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Testando a conectividade entre todas as estações\n")
    net.pingAll()

    info("*** Abrindo a interface de linha de comando (CLI)\n")
    CLI(net)

    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
