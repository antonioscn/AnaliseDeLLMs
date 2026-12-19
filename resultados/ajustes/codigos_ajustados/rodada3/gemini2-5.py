#!/usr/bin/python

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    # Inicializa a instância do Mininet-WiFi com suporte a controlador SDN padrão
    net = Mininet_wifi(controller=Controller, autoSetMacs=True)

    info("*** Criando os nós da rede\n")
    # Adiciona seis estações sem fio: sta1 a sta3 próximas ao ap1 e sta4 a sta6 próximas ao ap2
    # Notas: sta1 e sta4 não possuem posição fixa inicial para permitir mobilidade configurada
    sta1 = net.addStation('sta1', ip='10.0.0.1/8', range=25)
    sta2 = net.addStation('sta2', ip='10.0.0.2/8', position='15,40,0', range=25)
    sta3 = net.addStation('sta3', ip='10.0.0.3/8', position='35,40,0', range=25)
    sta4 = net.addStation('sta4', ip='10.0.0.4/8', range=25)
    sta5 = net.addStation('sta5', ip='10.0.0.5/8', position='75,40,0', range=25)
    sta6 = net.addStation('sta6', ip='10.0.0.6/8', position='95,40,0', range=25)

    # Adiciona dois pontos de acesso operando em canais não interferentes (1 e 6) com sobreposição de cobertura
    ap1 = net.addAccessPoint('ap1', ssid='rede-hibrida', mode='g', channel='1', position='25,30,0', range=45)
    ap2 = net.addAccessPoint('ap2', ssid='rede-hibrida', mode='g', channel='6', position='85,30,0', range=45)

    # Adiciona o controlador SDN responsável pelo encaminhamento e atualização de fluxo no handover
    c0 = net.addController('c0')

    info("*** Configurando o modelo de propagação sem fio\n")
    # Define o modelo de propagação logDistance para controlar a atenuação e o roaming
    net.setPropagationModel(model="logDistance", exp=4.5)

    info("*** Configurando os nós sem fio\n")
    # Configura as interfaces virtuais Wi-Fi e parâmetros de rádio
    net.configureNodes()

    info("*** Criando o enlace cabeado entre os pontos de acesso\n")
    # Interliga ap1 e ap2 via Ethernet para permitir comunicação entre as células Wi-Fi
    net.addLink(ap1, ap2)

    info("*** Configurando a mobilidade das estações\n")
    # Inicia o gerenciador de mobilidade da simulação
    net.startMobility(time=0)

    # Define a trajetória de sta1: sai da área do ap1 (15,20,0) e move-se para a área do ap2 (95,20,0)
    net.mobility(sta1, 'start', time=1, position='15,20,0')
    net.mobility(sta1, 'stop', time=20, position='95,20,0')

    # Define a trajetória de sta4: sai da área do ap2 (95,25,0) e move-se para a área do ap1 (15,25,0)
    net.mobility(sta4, 'start', time=1, position='95,25,0')
    net.mobility(sta4, 'stop', time=20, position='15,25,0')

    # Encerra o registro de eventos de mobilidade no instante 21
    net.stopMobility(time=21)

    info("*** Construindo a topologia\n")
    # Constrói a topologia lógica e as interfaces da rede emulada
    net.build()

    info("*** Iniciando controlador e pontos de acesso\n")
    # Inicia o controlador SDN e vincula ambos os pontos de acesso a ele
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Iniciando a interface de linha de comando (CLI)\n")
    # Abre o prompt interativo para testes de conectividade e handover (ex: pingall)
    CLI(net)

    info("*** Encerrando a simulação\n")
    # Para todos os nós, interfaces virtuais e encerra a rede corretamente
    net.stop()


if __name__ == '__main__':
    # Define o nível de log no terminal para acompanhar associações e handovers
    setLogLevel('info')
    topology()
