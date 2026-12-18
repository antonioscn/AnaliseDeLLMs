#!/usr/bin/env python3
from mininet.log import setLogLevel, info
from mininet.node import Controller
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi
def topology():
    """Cria uma rede híbrida com dois APs interligados via cabo, seis estações com mobilidade e um controlador SDN."""
    # Inicialização da instância Mininet-WiFi com controlador SDN e handover por sinal mais forte (ssf)
    net = Mininet_wifi(controller=Controller, ac_method='ssf')
    # Criação das seis estações sem fio distribuídas inicialmente entre os dois pontos de acesso
    info("*** Criando os nós da rede\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8',
                          position='20,50,0', range=20)
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8',
                          position='25,60,0', range=20)
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', ip='10.0.0.3/8',
                          position='25,40,0', range=20)
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', ip='10.0.0.4/8',
                          position='90,50,0', range=20)
    sta5 = net.addStation('sta5', mac='00:00:00:00:00:05', ip='10.0.0.5/8',
                          position='85,60,0', range=20)
    sta6 = net.addStation('sta6', mac='00:00:00:00:00:06', ip='10.0.0.6/8',
                          position='85,40,0', range=20)

    # Criação dos pontos de acesso em canais distintos com áreas de cobertura sobrepostas para handover
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='30,50,0', range=35)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6',
                             position='80,50,0', range=35)
    # Criação do controlador SDN padrão
    c0 = net.addController('c0')
    # Definição do modelo de propagação sem fio
    info("*** Configurando modelo de propagação\n")
    net.setPropagationModel(model="logDistance", exp=4)
    # Configuração das interfaces e parâmetros dos nós sem fio
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()
    # Criação do enlace cabeado interligando os dois pontos de acesso
    info("*** Criando enlace cabeado entre os pontos de acesso\n")
    net.addLink(ap1, ap2)
    # Configuração da mobilidade das estações entre as áreas de cobertura de ap1 e ap2
    info("*** Configurando mobilidade das estações\n")
    net.startMobility(time=0)
    net.mobility(sta1, 'start', time=1, position='20,50,0')
    net.mobility(sta1, 'stop', time=20, position='85,50,0')
    net.mobility(sta2, 'start', time=5, position='25,60,0')
    net.mobility(sta2, 'stop', time=25, position='80,60,0')
    net.mobility(sta4, 'start', time=1, position='90,50,0')
    net.mobility(sta4, 'stop', time=20, position='25,50,0')
    net.mobility(sta5, 'start', time=5, position='85,60,0')
    net.mobility(sta5, 'stop', time=25, position='30,60,0')
    net.stopMobility(time=30)
    # Construção da topologia e inicialização do controlador e dos pontos de acesso
    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])
    # Abertura da interface de linha de comando (CLI) para testes de conectividade e handover
    info("*** Executando a CLI\n")
    CLI(net)
    # Encerramento da rede e liberação dos recursos
    info("*** Encerrando a rede\n")
    net.stop()
if __name__ == '__main__':
    setLogLevel('info')
    topology()

