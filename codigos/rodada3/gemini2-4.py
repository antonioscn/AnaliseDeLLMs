#!/usr/bin/python

from mininet.node import Controller
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI


def topology():
    # Inicializa a rede Mininet-WiFi com o controlador SDN padrão
    net = Mininet_wifi(controller=Controller)

    info("*** Criando os nós da rede\n")
    # Adiciona quatro estações sem fio com posições próximas aos respectivos APs
    sta1 = net.addStation('sta1', ip='10.0.0.1/8', position='10,20,0')
    sta2 = net.addStation('sta2', ip='10.0.0.2/8', position='30,20,0')
    sta3 = net.addStation('sta3', ip='10.0.0.3/8', position='80,20,0')
    sta4 = net.addStation('sta4', ip='10.0.0.4/8', position='100,20,0')

    # Adiciona dois pontos de acesso operando em canais não sobrepostos (1 e 6)
    ap1 = net.addAccessPoint('ap1', ssid='ssid-ap1', mode='g', channel='1', position='20,30,0')
    ap2 = net.addAccessPoint('ap2', ssid='ssid-ap2', mode='g', channel='6', position='90,30,0')

    # Adiciona o controlador SDN padrão
    c0 = net.addController('c0')

    info("*** Configurando o modelo de propagação sem fio\n")
    # Define o modelo de atenuação de sinal para delimitar o alcance de cobertura
    net.setPropagationModel(model="logDistance", exp=4.5)

    info("*** Configurando os nós sem fio\n")
    # Configura os rádios virtuais (mac80211_hwsim) e as interfaces Wi-Fi
    net.configureNodes()

    info("*** Criando os enlaces sem fio e cabeado\n")
    # Associa sta1 e sta2 ao ap1 via enlace sem fio
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)

    # Associa sta3 e sta4 ao ap2 via enlace sem fio
    net.addLink(sta3, ap2)
    net.addLink(sta4, ap2)

    # Interliga ap1 e ap2 através de um enlace cabeado (Ethernet)
    net.addLink(ap1, ap2)

    info("*** Construindo a topologia\n")
    # Constrói toda a estrutura lógica e as interfaces da rede emulada
    net.build()

    info("*** Iniciando controlador e pontos de acesso\n")
    # Ativa o controlador SDN e vincula ambos os pontos de acesso a ele
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Iniciando a interface de linha de comando (CLI)\n")
    # Abre o prompt interativo do Mininet-WiFi para validação (ex: pingall)
    CLI(net)

    info("*** Encerrando a rede\n")
    # Finaliza a simulação e limpa as interfaces virtuais criadas
    net.stop()


if __name__ == '__main__':
    # Define o nível de log para exibição no terminal
    setLogLevel('info')
    topology()
