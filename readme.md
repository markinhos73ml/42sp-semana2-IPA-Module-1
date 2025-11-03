## Ex01

Utilizar o comando <br>`bash http_client.sh` 

## Ex02
Utilizar os comandos:<br>`bash http_server.sh`<br>
Abrir outro terminal e executar o cUrl:<br>`curl localhost:8000/user.json`
<br>

## Ex03
Utilizar o comando <br>`python3 validate.py member.json`

## Ex04
Utilizar os comandos:

`docker build -t myecho .`<br>
`docker run --rm myecho`<br>
Hello from inside the container<br>
`docker run --rm myecho "Olá do Container!"`<br>
Olá do Container!

## Ex05

Utilizar os comandos:<br>


Comportamento padrão:<br>
`docker build -t myserver .`<br>
`docker run --rm -d -p 8080:8080 myserver`<br>
`curl localhost:8080`<br>
This is my default site<br>

Comportamento personalizado:<br>
`docker run --rm -d -p 3000:3000 -v ./newsite:/newsite myserver 3000 -d /newsite`<br>
`curl localhost:3000`<br>
This is my new site