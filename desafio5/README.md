# Criando dois conteiners que podem ser acessados por outro, servindo como gateway para o usuário

## Arquitetura (TL;DR)

Os dois serviços disponibilizam as formas JSON de seus dicionários. Em vez de acessar eles de forma direta, o usuário pode acessar eles por um gateway que pede as informações para os dois conteiners e depois repassa elas para o usuário que não tem nenhuma suspeita que acabou de interagir com 3 conteiners separados. Tudo isso é orquestrado pelo docker-compose.

Esses serviços estão organizados da seguinte forma:

```
desafio5/
  |---gateway/
  |      |
  |      |----Dockerfile
  |      |----app.py
  |
  |---orders/
  |      |
  |      |----Dockerfile
  |      |----app.py
  |
  |---users/
  |      |
  |      |----Dockerfile
  |      |----app.py
```

## Dockerfiles

Todos os Dockerfiles são quase que idênticos. Eles importam uma versão pequena do python para não ocupar muito espaço dentro do conteiner, instalam flask (em todos os 3 casos) e requests (apenas no gateway) dentro do conteiner pois o python não tem essas bibliotecas de forma nativa, copiam o código para dentro de seus conteiners e então mandam os conteiners executarem comandos que acionam os seus códigos assim que começarem, para o código começar a rodar o mais rápido possível.

## orders e users

Os dois importam o flask junto com o jsonify. Depois de seguir a sintaxe do flask, cada um deles cria um dicionário com dados diferentes (orders cria uma lista de pedidos com id, nome do item e preço, enquanto que users cria uma lista com id e nomes de usuários) e então codifica esses dados para a forma de JSON. Os dois então abrem as portas para que qualquer um dentro do computador possa os acessar (por meio do IP `0.0.0.0`) e deixam abertos os ports 8000 e 5000 deles mesmos respectivamente.

## gateway

O gateway import o flask junto com o jsonify também, mas também importa requests para poder lidar com as requisições de quaisquer pessoas que queiram acessar os serviços pelo gateway.

Depois de seguir a sintaxe do flask, o gateway se dividi em dois. Uma parte do código escuta para ver se alguém que ir para orders pelo gateway. Se sim, ele faz pedido usando `host.docker.internal:8000` para indicar que quer acessar o resto do computador e ver o port 8000 dele. Depois disso, ele decodifica a resposta que recebeu e então transforma ela em JSON de novo para o navegador do usuário ver. Na outra parte do código, ele escuta se alguém que acessar o users pelo gateway. Se sim, ele faz pedido usando `host.docker.internal:5000` para indicar que quer acessar o resto do computador e ver o port 5000 dele. Depois disso, ele decodifica a resposta que recebeu e então transforma ela em JSON de novo para o navegador do usuário ver.

Finalmente, o gateway fala que está livre para ser acessado pelo resto do computador.

## docker-compose

O docker-compose é bem simples. Ele estabelece o nome de cada serviço, a pasta onde precisa ser encontrado o Dockerfile para construir cada conteiner e os ports onde cada um está disponível para o resto do computador.

O gateway, além de fazer tudo isso, também pede no docker-compose que os outros dois serviços sejam carregados primeiro antes que ele rode (usando o `depends_on`).

## Rodando o código

Navegue até a pasta `projeto2/desafio5/` no terminal e use esse comando:

```bash
docker-compose up --build
```

Depois, para acessar os users e as orders pelo gateway, acesse esses links enquanto os conteiners estão rodando:

users: `http://localhost:3000/users`

orders: `http://localhost:3000/orders`