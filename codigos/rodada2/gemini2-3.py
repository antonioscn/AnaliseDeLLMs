#!/usr/bin/python

"""
Simulação Mininet-WiFi: Topologia com 2 pontos de acesso (ap1, ap2) interligados
via enlace cabeado, 4 estações sem fio (sta1-sta4, duas por AP) e 1 controlador (c0).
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
    # Adiciona as estações vinculadas à área de cobertura de ap1
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8',
                          position='15,50,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8',
                          position='35,50,0')

    # Adiciona as estações vinculadas à área de cobertura de ap2
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', ip='10.0.0.3/8',
                          position='95,50,0')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', ip='10.0.0.4/8',
                          position='115,50,0')

    # Adiciona os dois pontos de acesso em canais distintos e posições separadas
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='25,50,0', range=35)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6',
                             position='105,50,0', range=35)

    # Adiciona o controlador SDN ativo
    c0 = net.addController('c0', controller=Controller, ip='127.0.0.1', port=6633)

    info("*** Configurando o modelo de propagação e os nós Wi-Fi\n")
    # Define o modelo de atenuação de sinal e aplica as configurações aos nós
    net.setPropagationModel(model="logDistance", exp=4)
    net.configureNodes()

    info("*** Criando os enlaces sem fio e cabeado\n")
    # Conecta sta1 e sta2 ao ponto de acesso ap1 (sem fio)
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Conecta sta3 e sta4 ao ponto de acesso ap2 (sem fio)
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    # Interliga ap1 e ap2 através de um enlace cabeado
    net.addLink(ap1, ap2)

    info("*** Configurando a mobilidade\n")
    # Mantém as estações posicionadas dentro do alcance de seus respectivos APs
    net.startMobility(time=0)
    net.mobility(sta1, 'start', time=1, position='15,50,0')
    net.mobility(sta2, 'start', time=1, position='35,50,0')
    net.mobility(sta3, 'start', time=1, position='95,50,0')
    net.mobility(sta4, 'start', time=1, position='115,50,0')
    net.mobility(sta1, 'stop', time=2, position='15,50,0')
    net.mobility(sta2, 'stop', time=2, position='35,50,0')
    net.mobility(sta3, 'stop', time=2, position='95,50,0')
    net.mobility(sta4, 'stop', time=2, position='115,50,0')
    net.stopMobility(time=3)

    info("*** Construindo e iniciando a rede\n")
    # Constrói a topologia e inicia o controlador e os dois pontos de acesso
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Iniciando a CLI do Mininet-WiFi\n")
    # Abre a interface interativa para testes de conectividade (ex: sta1 ping sta4)
    CLI(net)

    info("*** Encerrando a rede\n")
    # Finaliza os processos e remove as interfaces virtuais criadas
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
