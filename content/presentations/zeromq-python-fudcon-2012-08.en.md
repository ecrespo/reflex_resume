---
paginate: true
footer: ZeroMQ and Python · FUDCon Latam 2012 · Ernesto Crespo
---

<!-- _class: lead -->

# Message Queuing System with ZeroMQ and Python

Ernesto Crespo
Email: ecrespo@gmail.com
Twitter: @_seraph1
Blog: http://ernesto-ecrespo.blogspot.com

---

## Agenda

- What is ZeroMQ?
- Implementing a messaging layer with ZeroMQ
- Transport types
- Messaging patterns
- Selecting infrastructure
- Communication patterns:
- Request/Reply pattern
- Publish/Subscribe (PUB/SUB) pattern
- PUSH/PULL pattern
- PAIR messaging pattern

<!-- Other examples: | REQ/REP and PUB/SUB | Multicast | Benchmarks | License | References -->

---

## What is ZeroMQ?

- It is a high-performance asynchronous messaging library
- designed for use in scalable distributed or
- concurrent applications.
- It is a library that supports different network communication patterns.
- ZeroMQ uses internal queues for message buffering so it does not
- block applications when sending messages.
- Fast: 8M msg/sec, 30 µs latency.
- License: LGPL
- Cross-platform and multi-language (more than 30 programming languages)

---

## Implementing a Messaging Layer with ZeroMQ

- Implementing a ZeroMQ messaging layer requires 3 steps:
- 1. Select transport (ipc, tcp, epgm, inproc, and pgm).
- 2. Select infrastructure.
- 3. Select messaging pattern.

---

## Transport Types

- ZeroMQ supports several transport layer styles:
- tcp://host:port, processes over a TCP network.
- inproc://host, threads within a single process.
- ipc:///tmp/file, Unix socket enabling inter-process
- communication.
- pgm://interface:address:port and epgm://interface:address:port
- support the OpenPGM library for multicast communication over IP
- (pgm) and over UDP (epgm).

---

## Messaging Patterns

- The core ZeroMQ patterns are:
- Request/Reply: bidirectional, load-balanced, and state-based.
- Publish/Subscribe: publishes to multiple recipients from one source.
- Push/Pull (pipeline): distributes data to nodes in a pipeline.
- Pair: exclusive peer-to-peer communication.

---

## Selecting Infrastructure

- After defining the transport type, you need to consider how the
- different components connect.
- Device types:
- 1. Queue: a forwarder for the REQ/REP pattern.
- 2. Forwarder: a forwarder for the PUB/SUB pattern.
- 3. Streamer: a forwarder for the pipelined pattern.

---

## REQ/REP Pattern

- Bidirectional communication that facilitates load balancing and is
- state-based.
- This pattern is very common and is typically used by several services
- such as: HTTP, POP, or IMAP.

---

## REQ/REP Server

- #!/usr/bin/env python
- # Import zeromq
- import zmq
- # Create the zmq context instance.
- context = zmq.Context()
- # Define the socket with the REP reply parameter.
- socket = context.socket(zmq.REP)
- # Bind the IP address and port where the server listens for requests.
- socket.bind("tcp://127.0.0.1:5000")
- # Define a counter

<!-- c = 1 | # Start a loop that only terminates if the letter q is received. | while True: | # Receive messages. | msg = socket.recv() | # Check if message length is 1 and equals the letter q to break the loop | if len(msg) == 1 and msg == "q": | break | # Split the incoming string data separated by : | datos = msg.split(":") | # Add the received numbers. | resultado = int(datos[0]) + int(datos[1]) | # Display the result on screen | print "Iteracion: %s ,He recibido: %s, el resultado es: %s " %(c,msg,resultado) | # Send the result back to the client | socket.send(str(resultado)) | # Increment the counter. | c += 1 -->

---

## REQ/REP Client

- #!/usr/bin/env python
- # Import zeromq and random
- import zmq
- import random
- # Create the context instance
- context = zmq.Context()
- # Create the socket and pass the REQ request argument
- socket = context.socket(zmq.REQ)
- # Connect to the IP and port where the server is listening
- socket.connect("tcp://127.0.0.1:5000")

<!-- # Run a loop of 1000 iterations | for i in range(1000): | # Build the message string with 2 random arguments | msg = "%s:%s" %(random.randint(1, 1000),random.randint(1, 1000)) | # Send the message to the server | socket.send(msg) | # Receive the message from the server | msg_in = socket.recv() | # Display the sent data and result on screen | print "Iteracion: %s, Enviado: %s, Recibido: %s" %(i,msg,msg_in) | # When iteration 999 is reached, send the letter q to finish | if i == 999: socket.send("q") -->

---

## PUB/SUB Pattern

- In this pattern, components are loosely coupled, which helps
- greatly with scaling since there is no need to worry
- about subscribers.
- You can think of services like XMPP or Twitter, where messages
- only reach the people who are subscribed to receive them.

---

## PUB/SUB Pattern Server

- #!/usr/bin/env python
- # Import ZeroMQ
- import zmq
- # Import choice from random
- from random import choice
- # Create the context instance
- context = zmq.Context()
- # Create the socket passing the PUB publish argument
- socket = context.socket(zmq.PUB)
- # Bind the IP and port it will listen on.

<!-- socket.bind("tcp://127.0.0.1:5000") | # Import sleep | from time import sleep | # Create a list of countries and events | paises = ['holanda','brasil','alemania','portugal','argentina','italia','rusia','venezuela'] | eventos = ['tarjeta amarilla','tarjeta roja','gol','corner','falta' ] -->

---

## PUB/SUB Pattern Server

- # Create a counter with initial value 1
- c = 1
- # Create an infinite loop
- while True:
- # Build a message randomly picking a country and an event
- mensaje = choice( paises) + " " + choice(eventos)
- # Display the counter value and message on screen.
- print "-&gt;",c , mensaje
- # Send the message
- socket.send(mensaje)

<!-- # Add a 1-second delay | sleep(1) | # Increment the counter | c += 1 | # If 180 is reached, break the loop; otherwise continue. | if c == 180: | break | else: | continue -->

---

## PUB/SUB Pattern Client 1

- #!/usr/bin/env python
- # Import ZeroMQ
- import zmq
- # Import sleep from time
- from time import sleep
- # Create the ZeroMQ context instance
- context = zmq.Context()
- # Create the SUB subscriber socket
- socket = context.socket(zmq.SUB)
- # Connect to the server's IP and port

<!-- socket.connect("tcp://127.0.0.1:5000") | # Set a subscriber socket option for argentina and venezuela | socket.setsockopt(zmq.SUBSCRIBE, "argentina") | socket.setsockopt(zmq.SUBSCRIBE, "venezuela") | # Set initial value of a counter | c = 1 | # Create an infinite loop | while True: | # Display the counter value and received message on screen | print c, "-&gt;",socket.recv() | # Add a 1-second delay in each iteration | sleep(1) | # Increment the counter by 1 | c += 1 | # If the counter reaches 90, break the loop; otherwise continue | if c == 90: | break | else: | continue -->

---

## PUB/SUB Pattern Client 2

- #!/usr/bin/env python
- # Import ZeroMQ
- import zmq
- # Import sleep from time
- from time import sleep
- # Create the ZeroMQ context instance
- context = zmq.Context()
- # Create the SUB subscriber socket
- socket = context.socket(zmq.SUB)
- # Connect to the server's IP and port

<!-- socket.connect("tcp://127.0.0.1:5000") | # Set a subscriber socket option for brasil and alemania | socket.setsockopt(zmq.SUBSCRIBE, "brasil") | socket.setsockopt(zmq.SUBSCRIBE, "alemania") | # Set initial value of a counter | c = 1 | # Create an infinite loop | while True: | # Display the counter value and received message on screen | print c, "-&gt;",socket.recv() | # Add a 1-second delay in each iteration | sleep(1) | # Increment the counter by 1 | c += 1 | # If the counter reaches 90, break the loop; otherwise continue | if c == 90: | break | else: | continue -->

---

## Sender, PUSH/PULL Pattern Example

- #!/usr/bin/python
- # Import ZeroMQ and random
- import zmq
- import random
- # Create the context instance
- context = zmq.Context()
- # Create the socket with the PUSH argument
- envio =context.socket(zmq.PUSH)
- # Bind the socket to listen on all IPs and port 5557
- envio.bind("tcp://*:5557")

<!-- # Print that we must wait for workers to start | print "Hay que esperar que los workers se inicien" | # Pressing Enter starts the transmission process | raw_input() | print "Se inicia la transmision del trabajo..." | # Tuple of strings to be sent | cadenas = ['hola', 'aloha','hello','buenas noches','buenas tardes','buenos dias','bienvenido'] | # Create a loop to iterate over the tuple | for i in range(len(cadenas)): | cadena = cadenas[i] | envio.send(cadena) | print "Enviando: {0}".format(cadena) -->

---

## Workers, PUSH/PULL Pattern Example

- #!/usr/bin/python
- # Import ZeroMQ and sleep from time
- import zmq
- from time import sleep
- # Create the context instance
- context = zmq.Context()
- # Define the socket with the PULL argument
- recepcion = context.socket(zmq.PULL)
- # Connect the socket to localhost port 5557
- # This is the port where the sender pushes data

<!-- recepcion.connect("tcp://localhost:5557") | # Create the socket to send processed data with the PUSH argument | envio = context.socket(zmq.PUSH) | # Connect the socket to localhost and port 5558 | envio.connect("tcp://localhost:5558") | # Create a loop | # to receive what the sender transmits, | # process it (convert to uppercase), | # display it on screen, and send it. | # Each iteration has a 1-second delay | while True: | cadena = recepcion.recv() | print "Proceso:{0}".format(cadena) | envio.send(cadena.upper()) | sleep(1) -->

---

## Result, PUSH/PULL Pattern Example

- #!/usr/bin/python
- # Import ZeroMQ
- import zmq
- # Create the context instance
- context = zmq.Context()
- # Create the PULL socket that receives messages from the workers
- recepcion = context.socket(zmq.PULL)
- # Bind the socket to listen on all IPs on port 5558,
- # the port where workers send messages
- recepcion.bind("tcp://*:5558")

<!-- # Start a loop to receive messages | # from the workers and display them on screen | while True: | mensaje = recepcion.recv() | print "Recibo: {0}".format(mensaje) -->

---

## Pair Pattern

- Exclusive peer-to-peer communication.
- This ensures that if another node attempts to connect, it will not succeed if
- it is not declared.
- If it is declared, it establishes a connection and disconnects the previous node.

---

## Pair Pattern Server

- #!/usr/bin/env python
- # Import zmq
- import zmq
- # Create the context instance
- context = zmq.Context()
- # Create the PAIR-type socket
- socket = context.socket(zmq.PAIR)
- # Bind to an IP and port where the server listens.
- socket.bind("tcp://127.0.0.1:5555")
- # Create a loop.

<!-- while True: | # Receive a message from the client | mensaje = socket.recv() | # Display on screen | print "Recivo", mensaje | # Send the message back | socket.send(mensaje) -->

---

## Pair Pattern Client

- #!/usr/bin/env python
- # Import zmq
- import zmq
- # Create the context instance
- context = zmq.Context()
- # Create the socket with the PAIR message type argument.
- socket = context.socket(zmq.PAIR)
- # Connect to the server given the IP and port.
- socket.connect("tcp://127.0.0.1:5555")
- # Create a loop of 100 iterations.

<!-- for i in range(100): | # Define the message to send | mensaje = "mensaje %s" % i | # Send the message to the server | socket.send(mensaje) | # Display the message on screen | print "Enviando", mensaje | # Receive the message back | msg_in = socket.recv() | # Display the returned message on screen | print "Recibido:", msg_in -->

---

## REQ/REP and PUB/SUB Patterns

- #!/usr/bin/python
- # Import ZeroMQ
- import zmq
- # Create the context
- context = zmq.Context()
- # Create the socket with the REQ parameter
- socket = context.socket(zmq.REQ)
- # Connect the socket's IP and port.
- socket.connect("tcp://127.0.0.1:4000")
- # Generate Twitter-style messages and send them to the socket.

<!-- for i in ['@_seraph1 Esta es una prueba','@otro viendo el juego', '@_seraph1 otra prueba','@otro otro']: | socket.send(i) | msg_in = socket.recv() | Sender -->

---

## REQ/REP and PUB/SUB Patterns

- #!/usr/bin/env python
- # Import ZeroMQ
- import zmq
- # Import choice from random
- from random import choice
- # Create the context
- context = zmq.Context()
- # Define the receiving socket with the REP argument
- socket_recv = context.socket(zmq.REP)
- # Bind an IP and port to the receiving socket

<!-- socket_recv.bind("tcp://127.0.0.1:4000") | # Define the publishing socket with the PUB argument | socket = context.socket(zmq.PUB) | # Bind an IP and a different port from the previous socket | socket.bind("tcp://127.0.0.1:5000") | # Create a loop | while True: | # Receive the message from the receiving socket | msg = socket_recv.recv() | # Send the reply on the receiving socket | socket_recv.send(msg) | # Display the message on screen | print "Reenvio: {0}".format(msg) | # Send the message to the publishing socket | socket.send(msg) | Twitter -->

---

## REQ/REP and PUB/SUB Patterns

- #!/usr/bin/python
- # Import ZeroMQ
- import zmq
- # Create the context
- context = zmq.Context()
- # Create the subscription socket
- socket = context.socket(zmq.SUB)
- # Connect that socket to the IP and port where Twitter publishes
- socket.connect("tcp://127.0.0.1:5000")
- # Subscribe to listen for messages from @_seraph1

<!-- socket.setsockopt(zmq.SUBSCRIBE, "@_seraph1") | # Create a loop to receive messages | while True: | print "-&gt;",socket.recv() | Receiver 1: -->

---

## REQ/REP and PUB/SUB Patterns

- #!/usr/bin/python
- # Import ZeroMQ
- import zmq
- # Create the context
- context = zmq.Context()
- # Create the subscription socket
- socket = context.socket(zmq.SUB)
- # Connect that socket to the IP and port where Twitter publishes
- socket.connect("tcp://127.0.0.1:5000")
- # Subscribe to listen for messages from @otro

<!-- socket.setsockopt(zmq.SUBSCRIBE, "@otro") | # Create a loop to receive messages | while True: | print "-&gt;",socket.recv() | Receiver 2: -->

---

## Multicast

- #!/usr/bin/env python
- #
- # producer
- # Import ZeroMQ
- import zmq
- # Create the Context class instance.
- context = zmq.Context()
- # Define the socket with the PUB parameter
- socket = context.socket(zmq.PUB)
- # Set options on the socket

<!-- # This LINGER option with value zero discards unsent messages | socket.setsockopt(zmq.LINGER, 0) | # Connect the socket to the IP and port | # over multicast | socket.connect('epgm://192.168.10.96:5000') | # Create a loop | # if the text salir is entered, send it and exit the loop | # otherwise, send the text | while True: | mensaje = raw_input("-&gt;") | print mensaje | socket.send(mensaje) | if mensaje == "salir": break | socket.close() | Producer: -->

---

## Multicast

- #!/usr/bin/env python
- # Import ZeroMQ
- import zmq
- # Create the context class instance
- context = zmq.Context()
- # Define the socket with the SUB parameter
- socket = context.socket(zmq.SUB)
- # Connect the socket to the producer's IP and port
- # using the epgm transport
- socket.connect('epgm://192.168.10.96:5000')

<!-- # Define the text prefixes to subscribe to: | # prueba, hora, and salir. | socket.setsockopt(zmq.SUBSCRIBE, 'prueba') | socket.setsockopt(zmq.SUBSCRIBE, 'hora') | socket.setsockopt(zmq.SUBSCRIBE, 'salir') | # Define a loop, | # receive the data, | # if the text is salir display it on screen | # and exit the loop; otherwise display | # the text on screen | while True: | rcv = socket.recv() | print rcv | if rcv == "salir": beak | Consumer: -->

---

## Benchmark

- http://mikehadlow.blogspot.com/2011/04/message-queue-shootout.html

---

## License

- This document is licensed under the GNU Free Documentation
- License (GFDL). www.gnu.org
- Permission is granted to copy and distribute this document by any means, provided
- it is done under this same license, the original author is credited,
- and this notice is included.

---

## References:

- http://nichol.as/zeromq-an-introduction
- http://blog.pythonisito.com/2012/08/distributed-systems-with-zeromq.html
- http://mikehadlow.blogspot.com/2011/04/message-queue-shootout.html
- http://pop-servis.blogspot.com/2011/04/benchmarking-zeromq-over-network.html
- http://ernesto-ecrespo.blogspot.com/search/label/ZeroMQ
- http://www.zeromq.org/results:multicore-tests
- http://www.zeromq.org/results:10gbe-tests-v031
- http://blog.pythonisito.com/2012/08/zeromq-flow-control-and-other-options.html#more
