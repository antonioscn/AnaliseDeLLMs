#!/usr/bin/env python3

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    # Inicializa a instância do Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Cria as estações sem fio com posições dentro da área de cobertura de seus respectivos APs
    info("*** Criando os nós da topologia\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8', position='20,60,0')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8', position='20,40,0')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', ip='10.0.0.3/8', position='110,60,0')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', ip='10.0.0.4/8', position='110,40,0')

    # Cria os pontos de acesso em canais não interferentes (1 e 6) e alcance isolado
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1', position='30,50,0', range=30)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6', position='100,50,0', range=30)

    # Adiciona o controlador SDN padrão
    c0 = net.addController('c0')

    # Configura as interfaces sem fio e realiza a associação automática por posição e alcance
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    # Interliga os dois pontos de acesso através de um enlace cabeado
    info("*** Criando o enlace cabeado entre ap1 e ap2\n")
    net.addLink(ap1, ap2)

    # Constrói a topologia e inicia o controlador SDN e os pontos de acesso
    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Abre a interface de linha de comando interativa do Mininet-WiFi
    info("*** Iniciando a CLI\n")
    CLI(net)

    # Encerra todos os processos da simulação e limpa o ambiente
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
