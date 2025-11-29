# Usando o docker-compose para orquestrar vários serviços diferentes

## Arquitetura (TL;DR)

Fazemos um banco de dados PostgreSQL junto com um cache Redis. Esse cache ajuda a acelerar o banco de dados colocando informações na RAM. Usamos uma aplicação Flask que insere dados no PostgreSQL toda vez que um usuário entra no site da aplicação, algo que é facilitado pelo cache de antes. Tudo isso é orquestrado por um docker-composer e funciona dentro de uma rede interna para poder os serviços se comunicarem mais facilmente.

## Construindo o docker-compose

Colocamos três serviços no docker-compose: um de PostgreSQL, um de 
Redis e outro de Flask. 

Para o de PostgreSQL, nós usamos uma imagem PostgreSQL. Definimos o nome do usuário, a senha e o nome do banco. Finalmente, nós selecionamos a rede que queremos que o serviço se conecte com, uma rede interna `internalnetwork`. 

Para o do Redis nós simplesmente selecionamos uma imagem Redis e falamos que queremos usar a `internalnetwork` também.

Para o último serviço, o Flask, nós indicamos que iremos usar o Dockerfile da mesma pasta onde está o docker-compose para construir o serviço, indicamos que queremos nos conectar com a porta 5000 do computador enquanto liberamos a porta 5000 do conteiner para conexão com o resto da máquina. Também indicamos que esse serviço não irá rodar se o banco de dados e o cache não carregarem primeiro. Na seção do `environment`, nós definimos várias variáveis que o nosso código usará para se conectar com o banco de dados e o cache mais tarde. Nós então terminamos essa parte do docker-compose com o pedido de usar a `internalnetwork` como nos outros serviços.

Para terminar o arquivo nós estabelecemos a rede interna e colocamos ela como sendo `bridge` (totalmente isolada do resto do computador, só podendo sendo acessada de fora se houver uma conexão de dentro pra fora [ou seja, uma ponte]).

## Construindo o Dockerfile

Usamos uma versão pequena do python para não ocupar muito espaço no conteiner. Em seguida, nós pedimos que o conteiner rode vários pip installs quando começar para que ele possa ter as bibliotecas necessárias para executar o código, já que nem todas as funções que usamos no código são nativas. Também copiamos o código em sí para dentro conteiner e concluímos colocando dois comandos no terminal do conteiner assim que ele começar para que ele inicie o código o mais rápido possível.

## Construindo o código Flask

Depois de importar as bibliotecas necessárias e seguir a sintaxe do Flask, nós botamos uma pausa no código. A razão por isso é que, mesmo explicitando que o flask só roda quando o banco de dados e o cache começarem a rodar, o banco de dados demora para ficar pronto e precisamos dar um pouco de tempo até que o Flask possa conectar com ele.

Depois disso, nós alocamos algumas variáveis no código para as variáveis `environment` do docker-compose e usamos elas para se conectar com o Redis e o PostgreSQL respectivamente. Além disso, na parte do PostgreSQL, nós colocamos um cursor dentro do banco de dados que server como uma caneta para podermos enviar operações SQL diretamente para o banco, logo depois de salvarmos essas operações. A operação que colocamos aqui é para ele criar (se não existe ainda) uma tabela nova `historico` que tem um id automático como PRIMARY KEY e uma data que automaticamente é definida no momento da criação da linha.

Entrando na parte principal do código, Nós incrementamos um contador no cache toda vez que alguém acessa o site do conteiner. Assim que isso acontece, nós adicionamos uma linha no banco de dados falando o id e a data da visita e salvamos essas informações. Finalmente nós mostramos ao visitante o número de visitas que já houveram no site, incluindo esta, e depois rodamos o app como um todo, indicando que é acessível do computador principal com o IP `0.0.0.0` e no port 5000.

## Rodando o resultado

Navegue no terminal até que ele esteja na pasta `projeto2\desafio3`, e então envie isso:

```bash
docker-compose up --build
```

Navegue no seu browser para o link que ele irá mandar no terminal (geralmente costuma ser algo como `web-1 | * Running on http://NºdeIPaleatório:5000`). Você verá uma página vazia com uma mensagem do número de visitantes que já vieram para a página. Se quiser checar isso, recarregue a página e o número irá aumentar.