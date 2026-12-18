#!/usr/bin/python

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    # Inicializa a instância do Mininet-WiFi com suporte a controlador SDN
    net = Mininet_wifi(controller=Controller)

    info("*** Criando os nós da rede\n")
    # Adiciona duas estações sem fio com IPs na mesma sub-rede e posições definidas
    sta1 = net.addStation('sta1', ip='10.0.0.1/8', position='10,20,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/8', position='30,20,0')

    # Adiciona um ponto de acesso Wi-Fi operando no padrão 802.11g, canal 1
    ap1 = net.addAccessPoint('ap1', ssid='rede-wifi', mode='g', channel='1', position='20,30,0')

    # Adiciona o controlador SDN responsável pelo plano de controle
    c0 = net.addController('c0')

    info("*** Configurando o modelo de propagação sem fio\n")
    # Define o modelo de atenuação de sinal no meio sem fio
    net.setPropagationModel(model="logDistance", exp=4.5)

    info("*** Criando os enlaces sem fio\n")
    # Estabelece a associação sem fio entre cada estação e o ponto de acesso
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    info("*** Configurando os nós Wi-Fi\n")
    # Inicializa as interfaces virtuais sem fio (mac80211_hwsim) e parâmetros de rádio
    net.configureNodes()

    info("*** Construindo a topologia\n")
    # Constrói toda a estrutura lógica e interfaces da rede emulada
    net.build()

    info("*** Iniciando controlador e ponto de acesso\n")
    # Ativa o controlador SDN e vincula o ponto de acesso a ele
    c0.start()
    ap1.start([c0])

    info("*** Iniciando a interface de linha de comando (CLI)\n")
    # Abre o terminal interativo do Mininet-WiFi (ex: execute 'sta1 ping sta2')
    CLI(net)

    info("*** Encerrando a simulação\n")
    # Para todos os nós, interfaces virtuais e processos da rede
    net.stop()


if __name__ == '__main__':
    # Define o nível de detalhamento dos logs no terminal
    setLogLevel('info')
    topology()
