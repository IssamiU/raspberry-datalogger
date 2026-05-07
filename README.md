# Raspberry Datalogger IoT

Projeto desenvolvido pela equipe **TheDevs**.

Sistema IoT embarcado utilizando **Raspberry Pi 3 Model B**, sensor **DHT11**, Flask e Redis para coleta, armazenamento e disponibilização de dados de temperatura e umidade.

---

## 1. Objetivo do Projeto

O objetivo deste projeto é realizar a leitura automática de temperatura e umidade por meio de um sensor DHT11 conectado a uma Raspberry Pi.

Os dados coletados são armazenados localmente em um banco NoSQL Redis, executado via Docker, e podem ser consultados através de uma API REST desenvolvida com Flask.

---

## 2. Arquitetura do Sistema

```txt
Sensor DHT11
   ↓
sensor.py
   ↓
datalogger.py
   ↓
Redis em Docker
   ↓
app.py Flask API
   ↓
Cliente HTTP / Navegador / Insomnia / Postman
```

---

## 3. Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3 | Linguagem principal do projeto |
| Flask | Criação da API REST |
| Redis | Banco NoSQL local |
| Docker | Execução do Redis em container |
| Docker Compose | Orquestração do container Redis |
| Raspberry Pi | Placa responsável pela coleta local |
| DHT11 | Sensor de temperatura e umidade |
| adafruit-circuitpython-dht | Biblioteca para leitura do DHT11 |
| lgpio | Biblioteca auxiliar para GPIO na Raspberry |
| python-dotenv | Leitura de variáveis de ambiente |
| Flask-CORS | Liberação de acesso externo à API |
| SSH | Acesso remoto à Raspberry |

---

## 4. Estrutura do Projeto

```txt
raspberry-datalogger/
│
├── app.py
├── datalogger.py
├── sensor.py
├── database.py
├── docker-compose.yml
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## 5. Função de Cada Arquivo

### app.py

Arquivo principal da API Flask.

Responsabilidades:

- iniciar o servidor Flask;
- disponibilizar as rotas HTTP;
- permitir consulta das leituras salvas;
- permitir cadastro manual de leituras via POST.

---

### datalogger.py

Arquivo responsável pela coleta automática dos dados.

Responsabilidades:

- executar um loop contínuo;
- chamar a função de leitura do sensor;
- salvar os dados no Redis a cada intervalo definido;
- exibir logs no terminal.

---

### sensor.py

Arquivo responsável pela comunicação com o sensor DHT11.

Responsabilidades:

- acessar o GPIO da Raspberry;
- ler temperatura;
- ler umidade;
- tratar falhas temporárias do sensor.

---

### database.py

Arquivo responsável pela comunicação com o Redis.

Responsabilidades:

- conectar ao Redis;
- salvar leituras;
- listar leituras;
- gerar IDs incrementais para cada leitura.

---

### docker-compose.yml

Arquivo responsável por subir o Redis em container Docker.

---

### requirements.txt

Arquivo que lista as dependências Python necessárias para o projeto.

---

### .env

Arquivo de configuração local com variáveis de ambiente.

Exemplo:

```env
PORT=3000
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0
```

---

## 6. Ligação do Sensor DHT11

| DHT11 | Raspberry Pi |
|---|---|
| VCC | 3.3V |
| GND | GND |
| DATA | GPIO17 |

Observação:

No código, o sensor está configurado para usar:

```python
board.D17
```

Isso corresponde ao GPIO17 da Raspberry.

Recomendação:

Utilizar um resistor pull-up de 10kΩ entre VCC e DATA para melhorar a estabilidade da leitura.

---

## 7. Manual de Instalação Desde o Zero

Esta seção considera uma Raspberry Pi recém-configurada.

---

### 7.1 Atualizar o sistema

```bash
sudo apt update
sudo apt upgrade -y
```

---

### 7.2 Instalar Git

```bash
sudo apt install git -y
```

Verificar instalação:

```bash
git --version
```

---

### 7.3 Instalar Python, pip e venv

```bash
sudo apt install python3 python3-pip python3-venv -y
```

Verificar instalação:

```bash
python3 --version
pip3 --version
```

---

### 7.4 Instalar Docker

```bash
curl -fsSL https://get.docker.com | sh
```

Adicionar o usuário atual ao grupo Docker:

```bash
sudo usermod -aG docker $USER
```

Reiniciar a Raspberry:

```bash
sudo reboot
```

Depois de reiniciar, verificar:

```bash
docker --version
docker compose version
```

---

### 7.5 Clonar o repositório

```bash
git clone https://github.com/IssamiU/raspberry-datalogger.git
cd raspberry-datalogger
```

---

## 8. Configuração do Ambiente Python

### 8.1 Criar o ambiente virtual

Dentro da pasta do projeto:

```bash
python3 -m venv venv
```

---

### 8.2 Ativar o ambiente virtual

```bash
source venv/bin/activate
```

Quando o ambiente estiver ativo, o terminal deve mostrar algo parecido com:

```txt
(venv) raspberry@raspberrypi:~/raspberry-datalogger $
```

---

### 8.3 Instalar as dependências do requirements.txt

Com o `venv` ativo, rode:

```bash
pip install -r requirements.txt
```

---

### 8.4 Atualizar requirements.txt, caso instale novas bibliotecas

Sempre que instalar uma nova biblioteca, atualize o arquivo:

```bash
pip freeze > requirements.txt
```

---

## 9. Configuração do Arquivo .env

Crie o arquivo `.env`:

```bash
nano .env
```

Conteúdo recomendado:

```env
PORT=3000
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0
```

Salvar no nano:

```txt
CTRL + O
ENTER
CTRL + X
```

---

## 10. Subindo o Redis com Docker Compose

### 10.1 Conferir docker-compose.yml

Exemplo de `docker-compose.yml`:

```yml
services:
  redis:
    image: redis:7-alpine
    container_name: redis_raspberry
    restart: always
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    command: redis-server --appendonly yes

volumes:
  redis_data:
```

---

### 10.2 Subir o Redis

```bash
docker compose up -d
```

---

### 10.3 Verificar se o container está rodando

```bash
docker ps
```

Resultado esperado:

```txt
redis_raspberry
```

---

### 10.4 Testar Redis manualmente

```bash
docker exec -it redis_raspberry redis-cli
```

Dentro do Redis:

```bash
ping
```

Resposta esperada:

```txt
PONG
```

Para sair:

```bash
exit
```

---

## 11. Executando o Projeto

O projeto possui dois processos principais:

1. Datalogger: coleta os dados do sensor e salva no Redis.
2. API Flask: disponibiliza os dados via HTTP.

---

### 11.1 Executar o datalogger

Com o `venv` ativo:

```bash
python datalogger.py
```

O terminal deve mostrar mensagens parecidas com:

```txt
Datalogger iniciado...
Leitura salva | ID: 1 | Temp: 25.7°C | Umidade: 46%
```

Observação:

O sensor DHT11 pode apresentar falhas temporárias. Mensagens como `Checksum did not validate` podem ocorrer e não significam necessariamente erro fatal.

---

### 11.2 Executar a API Flask

Abra outro terminal, entre no projeto e ative o `venv` novamente:

```bash
cd raspberry-datalogger
source venv/bin/activate
python app.py
```

A API deve iniciar em:

```txt
http://0.0.0.0:3000
```

Também será exibido o IP local da Raspberry, por exemplo:

```txt
http://192.168.68.141:3000
```

---

## 12. Rotas da API

### 12.1 Rota inicial

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Verifica se a API está rodando |

Exemplo de acesso:

```txt
http://IP_DA_RASPBERRY:3000/
```

Exemplo de resposta:

```json
{
  "message": "API Raspberry Datalogger rodando - TheDevs"
}
```

---

### 12.2 Listar leituras

| Método | Rota | Descrição |
|---|---|---|
| GET | `/leituras` | Retorna as leituras salvas no Redis |

Exemplo de acesso:

```txt
http://IP_DA_RASPBERRY:3000/leituras
```

Exemplo de resposta:

```json
[
  {
    "id": 1,
    "deviceId": "DHT11-001",
    "temperature": 25.7,
    "humidity": 46,
    "createdAt": "2026-05-07T17:55:44.802205"
  }
]
```

---

### 12.3 Criar leitura manualmente

| Método | Rota | Descrição |
|---|---|---|
| POST | `/leituras` | Salva uma leitura manual no Redis |

Exemplo de body JSON:

```json
{
  "temperature": 25.7,
  "humidity": 46
}
```

Também é possível enviar `deviceId`:

```json
{
  "deviceId": "DHT11-001",
  "temperature": 25.7,
  "humidity": 46
}
```

Exemplo de resposta:

```json
{
  "message": "Leitura salva com sucesso",
  "id": "1"
}
```

Campos obrigatórios:

| Campo | Obrigatório | Descrição |
|---|---|---|
| temperature | Sim | Temperatura medida |
| humidity | Sim | Umidade medida |
| deviceId | Não | Identificador do sensor. Caso não seja enviado, usa `DHT11-001` |

---

## 13. Testando as Rotas

### 13.1 Testar pelo navegador

Acesse:

```txt
http://IP_DA_RASPBERRY:3000/
```

e:

```txt
http://IP_DA_RASPBERRY:3000/leituras
```

---

### 13.2 Testar com curl

GET inicial:

```bash
curl http://IP_DA_RASPBERRY:3000/
```

GET leituras:

```bash
curl http://IP_DA_RASPBERRY:3000/leituras
```

POST leitura:

```bash
curl -X POST http://IP_DA_RASPBERRY:3000/leituras   -H "Content-Type: application/json"   -d '{"temperature": 25.7, "humidity": 46}'
```

---

## 14. Verificando Dados Diretamente no Redis

Entrar no Redis:

```bash
docker exec -it redis_raspberry redis-cli
```

Listar leituras:

```bash
LRANGE readings 0 -1
```

Ver contador de IDs:

```bash
GET readings:id
```

Apagar todos os dados de teste:

```bash
FLUSHALL
```

Atenção: `FLUSHALL` apaga todos os dados do Redis.

---

## 15. Acesso Remoto via SSH

### 15.1 Ver hostname da Raspberry

Na Raspberry:

```bash
hostname
```

Exemplo esperado:

```txt
raspberrypi
```

---

### 15.2 Conectar usando hostname local

No computador da mesma rede:

```bash
ssh raspberry@raspberrypi.local
```

---

### 15.3 Conectar usando IP

Descobrir IP da Raspberry:

```bash
hostname -I
```

No outro computador:

```bash
ssh raspberry@IP_DA_RASPBERRY
```

---

## 16. Observações sobre HTTP e HTTPS

A API Flask está rodando em HTTP, não HTTPS.

Use:

```txt
http://IP_DA_RASPBERRY:3000
```

Não use:

```txt
https://IP_DA_RASPBERRY:3000
```

Caso use HTTPS por engano, podem aparecer erros no terminal como:

```txt
Bad request version
```

Isso não indica problema grave na API. Significa apenas que o navegador tentou acessar via HTTPS um servidor que está em HTTP.

---

## 17. Problemas Conhecidos

### 17.1 Erros temporários do DHT11

Mensagens comuns:

```txt
Checksum did not validate
A full buffer was not returned
```

Esses erros podem ocorrer porque o DHT11 é um sensor simples e instável.

Possíveis soluções:

- usar resistor pull-up de 10kΩ;
- evitar fios longos;
- conferir alimentação em 3.3V;
- conferir GPIO correto;
- aumentar intervalo entre leituras.

---

### 17.2 Redis não conecta

Verifique se o container está rodando:

```bash
docker ps
```

Se não estiver:

```bash
docker compose up -d
```

Teste:

```bash
docker exec -it redis_raspberry redis-cli
ping
```

---

### 17.3 API não acessa de outro computador

Verifique se o Flask está rodando em:

```python
app.run(host="0.0.0.0", port=port, debug=True)
```

Verifique também se está acessando com HTTP:

```txt
http://IP_DA_RASPBERRY:3000
```

---

## 18. Comandos Úteis

Ativar venv:

```bash
source venv/bin/activate
```

Desativar venv:

```bash
deactivate
```

Subir Redis:

```bash
docker compose up -d
```

Parar Redis:

```bash
docker compose down
```

Ver containers:

```bash
docker ps
```

Ver logs do Redis:

```bash
docker logs redis_raspberry
```

Entrar no Redis:

```bash
docker exec -it redis_raspberry redis-cli
```

Rodar datalogger:

```bash
python datalogger.py
```

Rodar API:

```bash
python app.py
```

Ver IP da Raspberry:

```bash
hostname -I
```

---

## 19. Equipe

Projeto desenvolvido pela equipe **TheDevs**.

