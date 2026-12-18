#!/usr/bin/env python
from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI
def topology():
    """Cria e executa uma topologia híbrida com dois APs, seis estações e mobilidade entre áreas de cobertura."""
    # Inicializa a instância do Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)
    info("*** Criando os nós da rede\n")
    # Adiciona o controlador SDN padrão
    c0 = net.addController('c0')
    # Adiciona os pontos de acesso em canais não interferentes (1 e 11)
    ap1 = net.addAccessPoint(
        'ap1',
        ssid='ssid-hibrida',
        mode='g',
        channel='1',
        position='30,40,0',
        range=45
    )
    ap2 = net.addAccessPoint(
        'ap2',
        ssid='ssid-hibrida',
        mode='g',

        channel='11',
        position='90,40,0',
        range=45
    )
    # Adiciona as estações sta1 a sta3 na área de cobertura inicial de ap1 (IP padrão do Mininet-WiFi)
    sta1 = net.addStation(
        'sta1',
        mac='00:00:00:00:00:01',
        position='20,30,0'
    )
    sta2 = net.addStation(
        'sta2',
        mac='00:00:00:00:00:02',
        position='30,30,0'
    )
    sta3 = net.addStation(
        'sta3',
        mac='00:00:00:00:00:03',
        position='40,30,0'
    )
    # Adiciona as estações sta4 a sta6 na área de cobertura inicial de ap2 (IP padrão do Mininet-WiFi)
    sta4 = net.addStation(
        'sta4',
        mac='00:00:00:00:00:04',
        position='80,30,0'
    )
    sta5 = net.addStation(
        'sta5',
        mac='00:00:00:00:00:05',
        position='90,30,0'
    )
    sta6 = net.addStation(
        'sta6',
        mac='00:00:00:00:00:06',
        position='100,30,0'
    )
    info("*** Configurando o modelo de propagação sem fio\n")
    net.setPropagationModel(model="logDistance", exp=4.5)
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()
    info("*** Criando o enlace cabeado entre os pontos de acesso\n")
    net.addLink(ap1, ap2)
    info("*** Configurando a mobilidade das estações\n")
    net.startMobility(time=0)
    # Deslocamento de sta1 (de ap1 para a área de cobertura de ap2)
    net.mobility(sta1, 'start', time=2, position='20,30,0')
    net.mobility(sta1, 'stop', time=20, position='95,30,0')
    # Deslocamento de sta6 (de ap2 para a área de cobertura de ap1)
    net.mobility(sta6, 'start', time=5, position='100,30,0')
    net.mobility(sta6, 'stop', time=25, position='25,30,0')
    net.stopMobility(time=26)
    info("*** Construindo e iniciando a rede\n")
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
