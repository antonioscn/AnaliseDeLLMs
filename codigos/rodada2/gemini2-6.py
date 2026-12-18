#!/usr/bin/python

"""
Simulação Mininet-WiFi: Topologia híbrida com dois pontos de acesso (ap1 no canal 1
e ap2 no canal 11) interligados por enlace cabeado, seis estações sem fio (sta1 a sta6)
com endereçamento IP padrão e mobilidade cruzada entre áreas de cobertura, gerenciadas
por um controlador SDN padrão (c0).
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
    # Adiciona as seis estações sem fio utilizando o endereçamento IP padrão do Mininet-WiFi
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04')
    sta5 = net.addStation('sta5', mac='00:00:00:00:00:05')
    sta6 = net.addStation('sta6', mac='00:00:00:00:00:06')

    # Adiciona ap1 (canal 1) e ap2 (canal 11) com mesmo SSID para permitir handover
    ap1 = net.addAccessPoint('ap1', ssid='rede-hibrida', mode='g', channel='1',
                             position='30,50,0', range=40)
    ap2 = net.addAccessPoint('ap2', ssid='rede-hibrida', mode='g', channel='11',
                             position='90,50,0', range=40)

    # Adiciona o controlador SDN padrão ativo
    c0 = net.addController('c0', controller=Controller, ip='127.0.0.1', port=6633)

    info("*** Configurando o modelo de propagação e os nós sem fio\n")
    # Define o modelo de atenuação de sinal e aplica as configurações dos nós
    net.setPropagationModel(model="logDistance", exp=4)
    net.configureNodes()

    info("*** Criando o enlace cabeado entre os pontos de acesso\n")
    # Interliga ap1 e ap2 através de um enlace cabeado
    net.addLink(ap1, ap2)

    info("*** Configurando a mobilidade das estações\n")
    # Inicia o controle de mobilidade da simulação
    net.startMobility(time=0)

    # Posições iniciais equilibradas: sta1-sta3 na cobertura de ap1; sta4-sta6 na de ap2
    net.mobility(sta1, 'start', time=2, position='20,60,0')
    net.mobility(sta2, 'start', time=1, position='30,40,0')
    net.mobility(sta3, 'start', time=3, position='35,55,0')
    net.mobility(sta4, 'start', time=4, position='100,60,0')
    net.mobility(sta5, 'start', time=1, position='90,40,0')
    net.mobility(sta6, 'start', time=3, position='85,55,0')

    # Posições finais com tempos distintos: sta1 migra para ap2 e sta4 migra para ap1
    net.mobility(sta1, 'stop', time=15, position='95,60,0')
    net.mobility(sta2, 'stop', time=10, position='25,40,0')
    net.mobility(sta3, 'stop', time=12, position='30,55,0')
    net.mobility(sta4, 'stop', time=18, position='25,60,0')
    net.mobility(sta5, 'stop', time=11, position='95,40,0')
    net.mobility(sta6, 'stop', time=14, position='90,55,0')

    # Encerra o agendamento de movimentos após a última estação parar
    net.stopMobility(time=20)

    info("*** Construindo e iniciando a rede\n")
    # Constrói a topologia e inicializa o controlador e os pontos de acesso
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Iniciando a interface de linha de comando (CLI)\n")
    # Abre a CLI interativa para monitoramento das associações e testes de ping
    CLI(net)

    info("*** Encerrando a rede\n")
    # Finaliza todos os processos e remove as interfaces virtuais criadas
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
