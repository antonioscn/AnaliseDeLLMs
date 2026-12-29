```python
#!/usr/bin/env python

'Exemplo de uma topologia híbrida com dois APs e mobilidade'

from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    "Cria a rede."
    net = Mininet_wifi()

    info("*** Criando os nós\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04')
    sta5 = net.addStation('sta5', mac='00:00:00:00:00:05')
    sta6 = net.addStation('sta6', mac='00:00:00:00:00:06')
    ap1 = net.addAccessPoint('ap1', ssid="simpletopo", mode="g",
                             channel="1", range=30)
    ap2 = net.addAccessPoint('ap2', ssid="simpletopo", mode="g",
                             channel="11", range=30)
    c0 = net.addController('c0')

    info("*** Configurando os nós\n")
    net.configureNodes()

    info("*** Associando as estações e criando os enlaces\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap1)
    net.addLink(sta4, ap2)
    net.addLink(sta5, ap2)
    net.addLink(sta6, ap2)
    net.addLink(ap1, ap2)

    info("*** Configurando a mobilidade\n")
    net.startMobility(time=0)
    net.mobility(sta1, 'start', time=1, position='10,30,0')
    net.mobility(sta4, 'start', time=1, position='50,30,0')
    net.mobility(sta1, 'stop', time=10, position='50,30,0')
    net.mobility(sta4, 'stop', time=10, position='10,30,0')
    net.stopMobility(time=11)

    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Executando a CLI\n")
    CLI(net)

    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
```