# redborder-syslog2kafka

Systemd unit that runs [x2kafka](https://github.com/redBorder/x2kafka) as the `redborder-syslog2kafka` service (syslog collector, UDP and TCP 514, Kafka topic `rb_vault`).

The configuration (`/etc/redborder-syslog2kafka/config.json`) is rendered by Chef (cookbook `rb-syslog2kafka`). It replaces the network syslog receiver of rsyslog; rsyslog keeps the local logging and listens only on `127.0.0.1:514/udp`.
