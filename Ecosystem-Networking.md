# Frust Networking Ecosystem

Frust supports a high-performance networking stack designed for everything from REST API communication to real-time audio synchronization.

## 1. `frust_net`
Core sockets and IP protocols.
* **`Ipv4Addr`**: Fundamental IP representation (`ip.fr`).
* **`TcpStream`**: Reliable, connection-oriented socket streams (`tcp.fr`).
* **`UdpSocket`**: Fast, connectionless datagram sockets, essential for OSC and low-latency games (`udp.fr`).

## 2. `frust_http`
Web protocol parsing and requests. Depends on `frust_net`.
* **`HttpRequest`**: Structured HTTP/1.1 requests (`request.fr`).
* **`HttpResponse`**: Response handling and status codes (`response.fr`).
* **Clients**: `http_get` stub for REST API communication.

## 3. `frust_websocket`
Real-time web protocol streaming. Depends on `frust_http`.
* **`WsFrame`**: WebSocket frame encoding and decoding logic (`frame.fr`).
* **Handshakes**: HTTP Upgrade header management (`handshake.fr`).

## 4. `frust_osc`
Open Sound Control (OSC) implementation over UDP. The industry standard for music software communication.
* **`OscMessage`**: Address patterns and type-tagged arguments (`message.fr`).
* **`OscBundle`**: Time-tagged bundles for sample-accurate DSP synchronization (`bundle.fr`).

---
*To use any of these in your project, add them to your `frate.json` dependencies and use `frate update`.*
