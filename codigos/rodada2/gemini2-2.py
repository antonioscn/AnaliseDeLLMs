#!/usr/bin/python

"""
Simulação Mininet-WiFi: Topologia simples com duas estações sem fio (sta1 e sta2),
um ponto de acesso (ap1) operando no canal 1 e um controlador SDN padrão (c0).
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
    # Adiciona as estações sem fio com endereços MAC, IPs e posições iniciais
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:02', ip='10.0.0.1/8',
                          position='10,20,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:03', ip='10.0.0.2/8',
                          position='30,20,0')

    # Adiciona o ponto de acesso configurado no canal 1 e modo IEEE 802.11g
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='20,20,0', range=50)

    # Adiciona o controlador SDN padrão ativo
    c0 = net.addController('c0', controller=Controller, ip='127.0.0.1', port=6633)

    info("*** Configurando o modelo de propagação e os nós sem fio\n")
    # Define o modelo de propagação e aplica as configurações dos nós Wi-Fi
    net.setPropagationModel(model="logDistance", exp=4)
    net.configureNodes()

    info("*** Criando os enlaces sem fio\n")
    # Conecta ambas as estações ao ponto de acesso via enlace sem fio
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    info("*** Configurando a mobilidade\n")
    # Define o intervalo de mobilidade mantendo as estações dentro do alcance do AP
    net.startMobility(time=0)
    net.mobility(sta1, 'start', time=1, position='10,20,0')
    net.mobility(sta2, 'start', time=1, position='30,20,0')
    net.mobility(sta1, 'stop', time=2, position='10,20,0')
    net.mobility(sta2, 'stop', time=2, position='30,20,0')
    net.stopMobility(time=3)

    info("*** Construindo e iniciando a rede\n")
    # Constrói a topologia e inicializa o controlador e o ponto de acesso
    net.build()
    c0.start()
    ap1.start([c0])

    info("*** Iniciando a interface de linha de comando (CLI)\n")
    # Abre a CLI interativa para execução de testes (ex: sta1 ping sta2)
    CLI(net)

    info("*** Encerrando a rede\n")
    # Finaliza a emulação e limpa as interfaces virtuais criadas
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
