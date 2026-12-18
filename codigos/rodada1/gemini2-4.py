#!/usr/bin/env python

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI

def topology():
    """Cria e executa uma topologia com dois APs não interferentes e quatro estações."""

    # Inicializa a rede Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    info("*** Criando os nós da rede\n")
    # Adiciona o controlador SDN padrão
    c0 = net.addController('c0')

    # Adiciona os pontos de acesso em canais não interferentes (1 e 6) e posições afastadas
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='ssid-ap1',
        mode='g',
        channel='1',
        position='20,40,0',
        range=30
    )
    ap2 = net.addAccessPoint(
        'ap2',
        ssid='ssid-ap2',
        mode='g',
        channel='6',
        position='100,40,0',
        range=30
    )

    # Adiciona sta1 e sta2 dentro da área de cobertura exclusiva de ap1
    sta1 = net.addStation(
        'sta1',
        ip='10.0.0.1/8',
        mac='00:00:00:00:00:01',
        position='15,30,0'
    )
    sta2 = net.addStation(
        'sta2',
        ip='10.0.0.2/8',
        mac='00:00:00:00:00:02',
        position='25,30,0'
    )

    # Adiciona sta3 e sta4 dentro da área de cobertura exclusiva de ap2
    sta3 = net.addStation(
        'sta3',
        ip='10.0.0.3/8',
        mac='00:00:00:00:00:03',
        position='95,30,0'
    )
    sta4 = net.addStation(
        'sta4',
        ip='10.0.0.4/8',
        mac='00:00:00:00:00:04',
        position='105,30,0'
    )

    info("*** Configurando o modelo de propagação sem fio\n")
    net.setPropagationModel(model="logDistance", exp=4.5)

    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    info("*** Interligando os pontos de acesso via enlace cabeado\n")
    net.addLink(ap1, ap2)

    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Testando a conectividade fim a fim entre todas as estações\n")
    net.pingAll()

    info("*** Iniciando a interface de linha de comando (CLI)\n")
    CLI(net)

    info("*** Encerrando a rede\n")
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
