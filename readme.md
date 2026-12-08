# Leitor de Placas

Sistema que lê a placa de um veículo pela webcam e registra a entrada e a saída em um estacionamento. Projeto do TCC (Projetos Integrados).

## Autores

Pietro de Paiva Araujo e Paulo Ricardo Ribeiro

## Como funciona

```
Webcam → Python (OpenCV + EasyOCR) → API (TypeScript) → MySQL → painel web
```

1. O Python captura uma imagem da webcam a cada 2 segundos.
2. Ele trata a imagem (cinza, redução de ruído, bordas com Canny, contornos), escolhe o retângulo com formato de placa e recorta.
3. O EasyOCR lê o texto. O programa fica com o texto de 7 caracteres e corrige as trocas mais comuns (por exemplo `Z` no lugar de `2`) nas posições que só aceitam número.
4. A placa é enviada para a API (`POST /acesso`). Se o veículo não tem uma estadia aberta, registra a entrada. Se tem, registra a saída.
5. O painel mostra as estadias, com entrada, saída, permanência e valor a pagar. Também permite registrar uma placa manualmente, quando a leitura automática falha.

A cobrança é de R$ 5,00 por hora, e toda fração de hora conta como hora cheia. O valor é calculado quando o veículo sai.

Não há cadastro nem autorização: o sistema trata o estacionamento como aberto, e qualquer placa lida é registrada. A mesma placa só é reenviada depois de 30 segundos, para a câmera não alternar entrada e saída enquanto o carro está parado na frente dela.

![Painel de controle do estacionamento](docs/Captura%20de%20tela%20de%202026-12-08%2010-51-54.png)

## Estrutura

```
leitorPlacas/
├── processamento/            Python: leitura da placa
│   ├── src/
│   │   ├── pipeline/         tratamento da imagem e localização da placa
│   │   ├── ocr/              leitura (EasyOCR) e correção do texto
│   │   ├── api/              envio da placa para o backend
│   │   ├── utils/            webcam e visualização
│   │   └── main.py
│   └── requirements.txt
├── backend/                  TypeScript + Express + MySQL
│   ├── src/                  routes, services, repositories, utils (placa e tarifa)
│   ├── schema.sql            criação do banco e das tabelas
│   └── .env.example
├── docs/                     captura de tela do painel
└── frontend/
    └── index.html            painel com a tabela de estadias e o registro manual
```

## Como rodar

Testado no Linux, com Python 3.13, Node 22 e MySQL 8.4.

### 1. Banco

```bash
mysql -u root -p < backend/schema.sql
```

Depois, crie um usuário para a aplicação (troque a senha):

```sql
CREATE USER 'placas'@'localhost' IDENTIFIED BY 'sua_senha';
GRANT ALL PRIVILEGES ON leitor_placas.* TO 'placas'@'localhost';
```

### 2. Backend

```bash
cd backend
cp .env.example .env     # preencha DB_PASSWORD
npm install
npm run dev
```

### 3. Leitura da placa

```bash
cd processamento
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
cd src
python main.py
```

A primeira execução baixa os modelos do EasyOCR e é lenta. As dependências são pesadas (PyTorch). Para encerrar, clique na janela da webcam e aperte ESC.

### 4. Painel

```bash
cd frontend
python3 -m http.server 5500
```

Abra `http://localhost:5500`. O backend precisa estar rodando.

## API

| Rota | O que faz |
|---|---|
| `POST /acesso` | recebe `{ "placa": "ABC1D23" }` e registra entrada ou saída |
| `GET /estadias` | lista as últimas 100 estadias, com a permanência em minutos e o valor a pagar |
| `GET /health` | confere a conexão com o banco |

## Limitações

- A localização da placa funciona com a placa de frente e relativamente perto da câmera. Com a placa pequena ou distante, o recorte costuma vir errado.
- O OCR muda de resultado entre um quadro e outro. A correção só troca letra por número nas posições 3, 5 e 6. Erros de letra por letra, ou na posição 4, não são corrigidos.
- Como o cadastro é automático, uma leitura errada que ainda tenha formato de placa cria um veículo que não existe e uma estadia aberta. Ela só é encerrada registrando a mesma placa pelo painel.
- O registro manual não pede confirmação e não tem função de desfazer.
- A tarifa é fixa no código (R$ 5,00 por hora, sem tolerância). Como o valor é calculado na consulta, mudar a tarifa altera também as estadias antigas.
- Foi testado com poucas fotos e placas. Ainda não existe uma medida de acerto (acurácia).
- O processamento roda na CPU, então a janela da webcam faz uma pausa curta a cada leitura.
- A API não tem autenticação e o CORS está aberto. Serve para uso local e demonstração.

## Tecnologias

Python, OpenCV, EasyOCR, Node.js, TypeScript, Express, MySQL, HTML e Tailwind CSS.