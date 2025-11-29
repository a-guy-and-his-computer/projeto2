# Criando um SQLite persistente que mostra todas as vezes que o container foi executado

## Arquitetura (TL;DR)

O Dockerfile usa o código da aplicação para criar um container que tem um banco de dados interno em SQLite. O docker-compose então cria um volume para esse banco de dados, sendo então possível armazenar esse banco de dados no computador em sí e garantir a persistência dos dados, mesmo que o container seja excluído por completo.

## Criando o código da aplicação

Usamos as bibliotecas `sqlite3` (para comandos relacionados com o banco de dados) e `os` (para comandos relacionados à armazenação e criação de pastas/banco de dados).

Começamos o código definindo qual será a pasta dentro do container onde iremos armazenar os dados (`/dados` nesse caso, que significa que criaremos uma pasta chamada "dados" na pasta origem do container). Logo então, usamos o `os.path.join` para juntar o caminho que queremos com o arquivo que queremos criar (`/dados` com `banco.db`). O uso desse comando é importante, pois ele identifica em qual ambiente está rodando e configura o caminho do banco de dados de acordo com isso (o que é importante já que o Windows prefere que paths sejam definidos com `\`, o que é o contrário do Linux, que usa paths com `/`). Depois nós criamos a pasta onde o banco de dados ficará, se ela não existir ainda.

Em seguida, nós criamos/nos conectamos (dependendo se essa é a primeira vez ou não) com o arquivo do banco de dados e fazemos uso de um cursor para fazer as operações de escrita e leitura dentro dele. Conectados com o arquivo, mandamos um comando para criar uma tabela que irá catalogar todas as vezes que o container foi executado, se ela já não existir é claro.

Toda vez que o container for executado, nós inserimos uma linha na tabela com a mensagem `Container executado com sucesso!`, e depois a salvamos. Assim, toda vez que o container for executado, terá uma linha correspondente dentro da tabela.

Finalmente, nós printamos as informações no terminal para o usuário ver. Fazemos isso extraindo o tabela com o nosso cursor de antes e depois percorrendo a tabela e imprimindo ela na tela (note como usamos `item[0]`. O `[0]` é importante porque cada resultado tabela é uma tupla da linha específica com a coluna. Usar o `[0]` é o mesmo que apenas pegar o resultado da linha, que é o que nós queremos). Depois nós lemos a quantidade de linhas que foram extraídas da tabela para dar o número de quantas vezes o container foi rodado, terminando com o fechamento da conexão entre o script e o arquivo do banco de dados.

## Criando o Dockerfile

Aqui usamos uma versão pequena do python como imagem base para não acabar ocupando muito espaço.

A linha "ENV PYTHONUNBUFFERED=1" é necessária por causa da maneira que o python funciona quando não está interagindo com um humano. Quando ele detecta que está falando com outra máquina, ele não coloca quaisquer prints de seu código no terminal para economizar o processamento da CPU. Ele só irá colocar os prints no terminal quando o programa terminar ou a quantidade de prints acaba excedendo 4KB de memória (o que demoraria muito com prints simples como os que estamos usando). Essa linha no Dockerfile força o python a usar a regra 1 dos prints (ou seja, "coloque no terminal todos os prints que tiver logo que acontecerem, porque você está falando com um humano).

Depois nós copiamos o código da aplicação para dentro do container e então fazemos com que o Dockerfile coloque "python" e "app.py" no terminal desse container logo que ele inicia, para ele rodar o código o mais rápido possível.

## Criando o docker-compose

No docker-compose, nós dizemos que o serviço vai usar o Dockerfile da pasta atual e que em vez de armazenar apenas na pasta `/dados` do container, nós iremos armazenar em uma pasta `\backup` dentro do computador principal.

Um ótimo exemplo pra isso é, se o container é uma caixa que está numa estante (o computador), o que nós estamos fazendo é basicamente fazer um buraco nessa caixa. O Docker acha que está armazenando dentro da caixa (na pasta `/dados`), mas quando a caixa é retirada da estante dá para perceber que os dados foram armazenados na estante (`\backup`) e não na caixa.

## Rodando o resultado

Navegue no terminal até que ele esteja na pasta `projeto2\desafio2`, e então envie isso:

```bash
docker-compose up --build
```

O terminal irá mostrar todas as linhas inseridas no banco de dados até agora, além do número de vezes que o container foi carregado.