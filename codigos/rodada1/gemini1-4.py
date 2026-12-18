#!/usr/bin/env python3

from mininet.log import setLogLevel, info
from mininet.node import Controller
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi

def topology():
    """Cria uma topologia com dois APs interligados via cabo, quatro estações posicionadas e um controlador SDN."""
    # Inicialização da instância Mininet-WiFi com controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    # Criação das estações sem fio com posições definidas próximas aos seus respectivos APs
    info("*** Criando os nós da rede\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8',
                          position='15,35,0', range=20)
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8',
                          position='25,25,0', range=20)
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', ip='10.0.0.3/8',
                          position='75,35,0', range=20)
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', ip='10.0.0.4/8',
                          position='85,25,0', range=20)

    # Criação dos pontos de acesso em canais não interferentes (1 e 6) e distantes entre si
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1',
                             position='20,30,0', range=25)
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6',
                             position='80,30,0', range=25)

    # Criação do controlador SDN padrão
    c0 = net.addController('c0')

    # Definição do modelo de propagação sem fio
    info("*** Configurando modelo de propagação\n")
    net.setPropagationModel(model="logDistance", exp=4)

    # Configuração dos nós Wi-Fi e associação automática baseada nas posições e alcances
    info("*** Configurando os nós sem fio\n")
    net.configureNodes()

    # Criação do enlace cabeado interligando os dois pontos de acesso
    info("*** Criando enlace cabeado entre os pontos de acesso\n")
    net.addLink(ap1, ap2)

    # Construção da topologia e inicialização do controlador e dos pontos de acesso
    info("*** Construindo e iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    # Abertura da interface de linha de comando (CLI) para verificação e testes
    info("*** Executando a CLI\n")
    CLI(net)

    # Encerramento da rede e liberação dos recursos
    info("*** Encerrando a rede\n")
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
