# Criando dois conteiners que comunicam um com outro através de requisições HTTP

## Arquitetura (TL;DR)

Os dois conteiners ficam em pastas separadas de acordo com a seguinte ordem:

```
desafio4/
  |
  |---servicoA/
  |      |
  |      |----Dockerfile
  |      |----app.py
  |
  |---servicoB/
  |      |
  |      |----Dockerfile
  |      |----app.py
```

O serviço A tem uma pequena lista de usuários que ele transforma em JSON e deixa disponíveis para todos do computador acessarem. O serviço B pega esses dados em forma de JSON por meio de requisição GET e printa no terminal todos os nomes da lista sem ser em forma de JSON.

## Dockerfiles

Baixamos uma imagem pequena do python para não gastar muito espaço dentro do conteiner. Também fazemos o conteiner instalar o flask (no caso do serviço A) ou o requests (no caso do serviço B) pois são bibliotecas necessárias que nós não temos nativamente dentro do python em nenhum dos dois casos.

Depois nós copiamos o código do python para dentro do conteiner e colocamos comandos no terminal para que execute o código assim que ele começar a funcionar.

## Serviço A

No código, importamos a biblioteca Flask junto com o jsonify dentro dela para que possamos enviar os dados para fora do conteiner. Depois de seguir a sintaxe do flask nós fazemos um dicionário simples para armazenar ids e nomes de usuários. Roteamos esses dados com a função `jsonify()`, o que converte o dicionário para um formato JSON, perfeito para ser mandado para a web.

Finalmente, nós rodamos o app com o IP do próprio computador (o que é uma maneira, nesse caso, de fazer com que qualquer parte do computador possa acessar o conteiner) e a porta por onde o serviço pode ser acessado.

Para continuar, é necessário que navegue-se pelo terminal para a pasta `projeto2/desafio4/servicoA/`, coloque-se no terminal `docker build -t servico_a .` para construir o conteiner e `docker run -p 5000:5000 servico_a` para rodá-lo. Acessando `5000:5000` no navegador irá mostrá o JSON crú, o que não é o que queremos. Para isso, precisamos criar o...

## Serviço B

Aqui nós importamos a biblioteca requests para podermos fazer requisições HTTP, algo que fazemos logo em seguida. Aqui, em vez de colocarmos `localhost:5000` ou `0.0.0.0:5000`, colocamos `host.docker.internal:5000`. A razão de fazermos isso é que o requests ficará confuso se colocarmos um daqueles dois anteriores e pensará que está pedindo por dados internamente (ou seja, dentro do conteiner em sí) e não do computador. Usamos esse nome para previnir isso.

Logo depois, nós fazemos uma variável que decodifica os dados de JSON de volta para o dicionário normal. Nós então fazemos um loop que mostra apenas os nomes dos usuários de forma que nem parecem que vieram de um JSON.

Para ver os resultados, é necessário que o serviço A esteja rodando e que nós estejamos na pasta `projeto2/desafio4/servicoB/` no terminal. Em seguida, precisamos colocar `docker build -t servico_b .` para construir o conteiner e `docker run servico_b` para rodá-lo. Ao contrário do serviço A, que é um servidor e está sempre ativo, o serviço B pega os resultados, mostra no terminal e então desliga. Para conseguir ver os resultados de novo, é preciso usar o comando de rodar o serviço B novamente.