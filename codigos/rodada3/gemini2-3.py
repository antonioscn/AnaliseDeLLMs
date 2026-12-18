#!/usr/bin/python

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    # Inicializa a instância do Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    info("*** Criando os nós da rede\n")
    # Adiciona quatro estações sem fio divididas em dois grupos espaciais
    sta1 = net.addStation('sta1', ip='10.0.0.1/8', position='10,20,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/8', position='30,20,0')
    sta3 = net.addStation('sta3', ip='10.0.0.3/8', position='70,20,0')
    sta4 = net.addStation('sta4', ip='10.0.0.4/8', position='90,20,0')

    # Adiciona dois pontos de acesso em canais não sobrepostos (1 e 6)
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1', position='20,30,0')
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6', position='80,30,0')

    # Adiciona o controlador SDN
    c0 = net.addController('c0')

    info("*** Configurando o modelo de propagação sem fio\n")
    # Define o modelo de propagação do sinal
    net.setPropagationModel(model="logDistance", exp=4.5)

    info("*** Configurando os nós sem fio\n")
    # Inicializa os módulos de rádio e interfaces virtuais Wi-Fi
    net.configureNodes()

    info("*** Criando os enlaces sem fio e cabeado\n")
    # Conecta sta1 e sta2 ao ap1 via Wi-Fi
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Conecta sta3 e sta4 ao ap2 via Wi-Fi
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    # Interliga os dois pontos de acesso por meio de um enlace cabeado (Ethernet)
    net.addLink(ap1, ap2)

    info("*** Construindo a topologia\n")
    # Constrói a topologia completa da rede
    net.build()

    info("*** Iniciando controlador e pontos de acesso\n")
    # Ativa o controlador SDN e vincula ambos os pontos de acesso a ele
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Iniciando a interface de linha de comando (CLI)\n")
    # Abre o prompt interativo para testes de conectividade (ex: pingall)
    CLI(net)

    info("*** Encerrando a simulação\n")
    # Para todos os nós e remove as interfaces virtuais criadas
    net.stop()


if __name__ == '__main__':
    # Define o nível de log para acompanhamento da execução
    setLogLevel('info')
    topology()
