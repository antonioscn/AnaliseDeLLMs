```python
#!/usr/bin/env python

from mininet.log import setLogLevel, info
from mn_wifi.cli import CLI
from mn_wifi.net import Mininet_wifi


def topology():
    "Cria a rede."
    net = Mininet_wifi()

    info("*** Criando os nós\n")
    sta1 = net.addStation('sta1', mac='00:00:00:00:00:01', ip='10.0.0.1/8')
    sta2 = net.addStation('sta2', mac='00:00:00:00:00:02', ip='10.0.0.2/8')
    sta3 = net.addStation('sta3', mac='00:00:00:00:00:03', ip='10.0.0.3/8')
    sta4 = net.addStation('sta4', mac='00:00:00:00:00:04', ip='10.0.0.4/8')
    sta5 = net.addStation('sta5', mac='00:00:00:00:00:05', ip='10.0.0.5/8')
    sta6 = net.addStation('sta6', mac='00:00:00:00:00:06', ip='10.0.0.6/8')
    ap1 = net.addAccessPoint('ap1', ssid="simpletopo1", mode="g",
                             channel="1", position='15,30,0', range=25)
    ap2 = net.addAccessPoint('ap2', ssid="simpletopo2", mode="g",
                             channel="6", position='55,30,0', range=25)
    c0 = net.addController('c0')

    info("*** Configurando os nós\n")
    net.configureNodes()

    info("*** Associando as estações\n")
    net.addLink(sta1, ap1)
    net.addLink(sta2, ap1)
    net.addLink(sta3, ap1)
    net.addLink(sta4, ap2)
    net.addLink(sta5, ap2)
    net.addLink(sta6, ap2)

    info("*** Criando o enlace entre os APs\n")
    net.addLink(ap1, ap2)

    net.startMobility(time=0)
    net.mobility(sta1, 'start', time=0, position='10,30,0')
    net.mobility(sta2, 'start', time=0, position='5,40,0')
    net.mobility(sta3, 'start', time=0, position='75,40,0')
    net.mobility(sta4, 'start', time=0, position='60,30,0')
    net.mobility(sta5, 'start', time=0, position='80,30,0')
    net.mobility(sta6, 'start', time=0, position='90,30,0')

    info("*** Iniciando a rede\n")
    net.build()
    c0.start()
    ap1.start([c0])
    ap2.start([c0])

    info("*** Executando a CLI\n")
    CLI(net)

    net.stopMobility(time=1)
    info("*** Encerrando a rede\n")
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
```