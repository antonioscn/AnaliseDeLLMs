#!/usr/bin/python

"""
Simulação Mininet-WiFi: Rede híbrida com 2 pontos de acesso (ap1, ap2) interligados
por enlace cabeado, 6 estações sem fio (sta1-sta6) distribuídas entre eles e
controlador SDN ativo (c0). Inclui mobilidade e handover entre áreas de cobertura.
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
    # Adiciona 3 estações inicialmente na área de cobertura de ap1 (x=30)
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8',
                          position='20,60,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8',
                          position='30,40,0')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', ip='10.0.0.3/8',
                          position='40,50,0')

    # Adiciona 3 estações inicialmente na área de cobertura de ap2 (x=90)
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', ip='10.0.0.4/8',
                          position='80,50,0')
    sta5 = net.addStation('sta5', mac='00:00:00:00:00:05', ip='10.0.0.5/8',
                          position='90,40,0')
    sta6 = net.addStation('sta6', mac='00:00:00:00:00:06', ip='10.0.0.6/8',
                          position='100,60,0')

    # Adiciona ap1 e ap2 com o mesmo SSID e alcance sobreposto (45m) para handover
    ap1 = net.addAccessPoint('ap1', ssid='rede-hibrida', mode='g', channel='1',
                             position='30,50,0', range=45)
    ap2 = net.addAccessPoint('ap2', ssid='rede-hibrida', mode='g', channel='6',
                             position='90,50,0', range=45)

    # Adiciona o controlador SDN ativo
    c0 = net.addController('c0', controller=Controller, ip='127.0.0.1', port=6633)

    info("*** Configurando o modelo de propagação e os nós sem fio\n")
    # Define o modelo de atenuação e aplica a configuração aos nós
    net.setPropagationModel(model="logDistance", exp=4)
    net.configureNodes()

    info("*** Criando os enlaces sem fio e o backbone cabeado\n")
    # Associa as estações iniciais aos seus respectivos pontos de acesso
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap1)
    net.addLink(sta4, ap2)
    net.addLink(sta5, ap2)
    net.addLink(sta6, ap2)

    # Interliga ap1 e ap2 através de um enlace cabeado
    net.addLink(ap1, ap2)

    info("*** Configurando a mobilidade e handover entre APs\n")
    # Configura deslocamento cruzado (sta3 vai de ap1 para ap2; sta4 vai de ap2 para ap1)
    net.startMobility(time=0)
    net.mobility(sta1, 'start', time=1, position='20,60,0')
    net.mobility(sta2, 'start', time=1, position='30,40,0')
    net.mobility(sta3, 'start', time=1, position='40,50,0')
    net.mobility(sta4, 'start', time=1, position='80,50,0')
    net.mobility(sta5, 'start', time=1, position='90,40,0')
    net.mobility(sta6, 'start', time=1, position='100,60,0')

    # Encerra o movimento após 20 segundos com sta3 e sta4 em novas áreas de cobertura
    net.mobility(sta1, 'stop', time=20, position='20,60,0')
    net.mobility(sta2, 'stop', time=20, position='30,40,0')
    net.mobility(sta3, 'stop', time=20, position='95,50,0')
    net.mobility(sta4, 'stop', time=20, position='25,50,0')
    net.mobility(sta5, 'stop', time=20, position='90,40,0')
    net.mobility(sta6, 'stop', time=20, position='100,60,0')
    net.stopMobility(time=21)

    info("*** Construindo e iniciando a rede\n")
    # Constrói a topologia e inicia o controlador e os pontos de acesso
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Iniciando a CLI do Mininet-WiFi\n")
    # Abre a CLI interativa para testes de comunicação contínua durante a mobilidade
    CLI(net)

    info("*** Encerrando a rede\n")
    # Finaliza todos os processos e limpa as interfaces virtuais
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
