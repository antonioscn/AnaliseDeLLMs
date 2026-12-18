#!/usr/bin/env python
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI
def topology():

    """Cria e executa uma rede híbrida com dois APs interligados e seis estações com mobilidade."""
    # Inicializa a rede Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)
    info("*** Criando os nós da rede\n")
    # Adiciona o controlador SDN
    c0 = net.addController('c0')
    # Adiciona dois pontos de acesso com o mesmo SSID e canais não interferentes para handover
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='rede-hibrida',
        mode='g',
        channel='1',
        position='30,40,0',
        range=45
    )
    ap2 = net.addAccessPoint(
        'ap2',
        ssid='rede-hibrida',
        mode='g',
        channel='6',
        position='90,40,0',
        range=45
    )
    # Adiciona três estações inicialmente na área de cobertura de ap1
    sta1 = net.addStation(
        'sta1',
        ip='10.0.0.1/8',
        mac='00:00:00:00:00:01',
        position='20,30,0'
    )
    sta2 = net.addStation(
        'sta2',
        ip='10.0.0.2/8',
        mac='00:00:00:00:00:02',
        position='30,30,0'
    )
    sta3 = net.addStation(
        'sta3',
        ip='10.0.0.3/8',
        mac='00:00:00:00:00:03',
        position='40,30,0'
    )
    # Adiciona três estações inicialmente na área de cobertura de ap2
    sta4 = net.addStation(
        'sta4',
        ip='10.0.0.4/8',
        mac='00:00:00:00:00:04',
        position='80,30,0'
    )
    sta5 = net.addStation(
        'sta5',
        ip='10.0.0.5/8',
        mac='00:00:00:00:00:05',
        position='90,30,0'
    )
    sta6 = net.addStation(
        'sta6',
        ip='10.0.0.6/8',
        mac='00:00:00:00:00:06',
        position='100,30,0'
    )
    info("*** Configurando o modelo de propagação sem fio\n")
    net.setPropagationModel(model="logDistance", exp=4.5)
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()
    info("*** Interligando os pontos de acesso via enlace cabeado\n")
    net.addLink(ap1, ap2)
    info("*** Configurando a mobilidade das estações entre as áreas de cobertura\n")

    net.startMobility(time=0)
    # Deslocamento de sta1 e sta2 da cobertura de ap1 para ap2
    net.mobility(sta1, 'start', time=2, position='20,30,0')
    net.mobility(sta1, 'stop', time=20, position='95,30,0')
    net.mobility(sta2, 'start', time=4, position='30,30,0')
    net.mobility(sta2, 'stop', time=22, position='85,50,0')
    # Deslocamento de sta4 e sta5 da cobertura de ap2 para ap1
    net.mobility(sta4, 'start', time=3, position='80,30,0')
    net.mobility(sta4, 'stop', time=21, position='25,50,0')
    net.mobility(sta5, 'start', time=5, position='90,30,0')
    net.mobility(sta5, 'stop', time=24, position='35,30,0')
    net.stopMobility(time=25)
    info("*** Construindo e iniciando a topologia\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])
    info("*** Iniciando a interface de linha de comando (CLI)\n")
    CLI(net)
    info("*** Encerrando a rede\n")
    net.stop()
if __name__ == '__main__':
    setLogLevel('info')
    topology()

