
# Gerando containers cliente e servidor que comunicam entre si através de uma rede customizada

## Arquitetura (TL;DR)

O script do cliente é usado pelo Dockerfile para criar o seu container. O docker-compose então pega esse Dockerfile junto com uma imagem pré-pronta do nginx para criar o servidor. O compose então coloca os dois na mesma rede onde os dois comunicam um com o outro (o cliente faz pings ao servidor e o servidor e cliente mandam o resultado desses pings no terminal)

## Criando o cliente

Criamos script que será usado pelo Dockerfile para o cliente no client.py que acessa a url do servidor (podemos usar nomes em vez de IPs porque eles vão estar na mesma rede). Esse script chama o servidor e mostra a resposta da requisição no terminal, esperando 2 segundos antes de tentar de novo para não acabar sobrecarregando o servidor.

Se algo der errado, o erro é colocado no terminal e o script tenta de novo depois de 2 segundos.

## Criando a Dockerfile do cliente

Usamos uma versão leve do python (para não gastar muito espaço com algo simples) como base da imagem do cliente.

A linha "ENV PYTHONUNBUFFERED=1" é necessária por causa da maneira que o python funciona quando não está interagindo com um humano. Quando ele detecta que está falando com outra máquina, ele não coloca quaisquer prints de seu código no terminal para economizar o processamento da CPU. Ele só irá colocar os prints no terminal quando o programa terminar ou a quantidade de prints acaba excedendo 4KB de memória (o que demoraria muito com prints simples como os que estamos usando). Essa linha no Dockerfile força o python a usar a regra 1 dos prints (ou seja, "coloque no terminal todos os prints que tiver logo que acontecerem, porque você está falando com um humano).

Depois o Dockerfile instala a biblioteca `requests` no python, pois ela não vem originalmente com ele e nós usamos ela para falar com o servidor no script anterior.

Logo em seguida o código do cliente é copiado para dentro do container e o Dockerfile coloca "python" e "client.py" no terminal desse container logo que ele inicia, para ele rodar o código o mais rápido possível.

## Criando o docker-compose

Aqui nós criamos os dois containers e a rede interna. 

O server usa a imagem do nginx, a porta 8080:80 (pode falar com o resto do computador através da porta 8080 do computador, através da porta 80 do próprio container) e usa a rede "internalnetwork" que é criada/selecionada no final do arquivo. Tecnicamente não é necessário usar uma porta 8080, já que toda comunicação é interna naturalmente, mas é bom para checar se o nginx está funcionando mesmo. (É só acessar http://localhost:8080 enquanto os containers estiverem rodando).

O cliente usa o Dockerfile para construir a imagem, usa a rede internalnetwork e então explicíta que não irá começar a rodar a não ser que o servidor tenha começado a rodar primeiro.

Finalmente, a rede é criada com o padrão bridge (funcionando como uma rede isolada do resto do computador e que só pode ser acessada através de certas pontes como a porta 8080:80 do servidor).

## Rodando o resultado

Navegue no terminal até que ele esteja na pasta `projeto2\desafio1`, e então envie isso:

```bash
docker-compose up --build
```

Aperte CNTRL+C no terminal para fechar os containers.