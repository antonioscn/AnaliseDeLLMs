#!/usr/bin/python

"""
Simulação Mininet-WiFi: Topologia com dois pontos de acesso (ap1 no canal 1 e
ap2 no canal 6) interligados por enlace cabeado, quatro estações sem fio
(sta1-sta2 associadas a ap1; sta3-sta4 associadas a ap2) e controlador SDN (c0).
"""

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():
    # Inicializa a rede Mininet-WiFi com controlador e ponto de acesso padrão
    net = Mininet_wifi(controller=Controller, accessPoint=OVSKernelAP)

    info("*** Criando os nós da rede\n")
    # Adiciona sta1 e sta2 posicionadas próximas a ap1 (alcance de 35m)
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8',
                          position='20,50,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8',
                          position='40,50,0')

    # Adiciona sta3 e sta4 posicionadas próximas a ap2 (alcance de 35m)
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', ip='10.0.0.3/8',
                          position='100,50,0')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', ip='10.0.0.4/8',
                          position='120,50,0')

    # Adiciona ap1 (canal 1) e ap2 (canal 6) em canais ortogonais não interferentes
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='30,50,0', range=35)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6',
                             position='110,50,0', range=35)

    # Adiciona o controlador SDN padrão ativo
    c0 = net.addController('c0', controller=Controller, ip='127.0.0.1', port=6633)

    info("*** Configurando o modelo de propagação e os nós sem fio\n")
    # Define o modelo de propagação de sinal e configura as interfaces Wi-Fi
    net.setPropagationModel(model="logDistance", exp=4)
    net.configureNodes()

    info("*** Criando os enlaces sem fio e cabeado\n")
    # Associa sta1 e sta2 ao ponto de acesso ap1
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Associa sta3 e sta4 ao ponto de acesso ap2
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    # Interliga os dois pontos de acesso por meio de um enlace cabeado
    net.addLink(ap1, ap2)

    info("*** Configurando a mobilidade\n")
    # Define o intervalo de mobilidade mantendo cada estação na cobertura do seu AP
    net.startMobility(time=0)
    net.mobility(sta1, 'start', time=1, position='20,50,0')
    net.mobility(sta2, 'start', time=1, position='40,50,0')
    net.mobility(sta3, 'start', time=1, position='100,50,0')
    net.mobility(sta4, 'start', time=1, position='120,50,0')
    net.mobility(sta1, 'stop', time=2, position='20,50,0')
    net.mobility(sta2, 'stop', time=2, position='40,50,0')
    net.mobility(sta3, 'stop', time=2, position='100,50,0')
    net.mobility(sta4, 'stop', time=2, position='120,50,0')
    net.stopMobility(time=3)

    info("*** Construindo e iniciando a rede\n")
    # Constrói a topologia e inicia o controlador e os pontos de acesso
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Iniciando a interface de linha de comando (CLI)\n")
    # Abre a CLI interativa para validação da rede (ex: pingall)
    CLI(net)

    info("*** Encerrando a rede\n")
    # Finaliza todos os nós, enlaces e interfaces virtuais
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
