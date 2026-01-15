<<<<<<< HEAD
# Tech Challenge – Pipeline Batch Bovespa

## Descrição do Projeto
Este projeto implementa as etapas iniciais de um pipeline de dados para ingestão
diária de dados do índice Ibovespa (B3), utilizando serviços da AWS como Amazon S3,
AWS Lambda e AWS Glue.

O objetivo é construir a base de um Data Lake, com ingestão automatizada e
orquestração de processamento orientada a eventos.

---

## Arquitetura do Pipeline (Requisitos 1 a 3)

Coleta diária dos dados da B3  
↓  
Geração de arquivo Parquet  
↓  
Amazon S3 (camada raw, particionada por data)  
↓  
Evento de criação de objeto no S3  
↓  
AWS Lambda  
↓  
AWS Glue Job  

---

## Requisitos Implementados

### Requisito 1 – Coleta de dados da B3 (granularidade diária)
Foi implementado um script em Python responsável por extrair dados do índice
Ibovespa com granularidade diária. A cada execução, é gerado um arquivo
correspondente a uma data específica, permitindo o controle histórico das
ingestões.

Arquivo principal:
- `extrair_b3.py`

---

### Requisito 2 – Ingestão no S3 em formato Parquet com partição diária
Os dados extraídos são convertidos para o formato **Parquet** e armazenados no
Amazon S3 na camada `raw`, utilizando particionamento por data de ingestão,
seguindo boas práticas de Data Lake.

Exemplo de estrutura no S3:

raw/ibovespa/ingestion_date=2026-01-15/

yaml
Copiar código

Arquivo gerado localmente:
- `data/b3_2026-01-15.parquet`

---

### Requisito 3 – Disparo automático de Lambda para iniciar Job Glue
O bucket S3 está configurado para acionar automaticamente uma função AWS Lambda
sempre que um novo arquivo Parquet é ingerido na camada raw. Essa função tem como
responsabilidade iniciar um Job de ETL no AWS Glue.

O processo é monitorado por meio de logs no Amazon CloudWatch.

---

## Estrutura do Projeto (até o momento)

Tech-Challenge-fase2/
├── README.md
├── extrair_b3.py
└── data/
└── b3_2026-01-15.parquet


---

## Dependências

### Ambiente Local
- Python 3.9 ou superior
- AWS CLI configurada com credenciais válidas
- Bibliotecas Python:
  - boto3
  - pandas
  - pyarrow
  - yfinance (ou fonte equivalente de dados da B3)

### Serviços AWS
- Amazon S3 (armazenamento dos dados brutos)
- AWS Lambda (orquestração do pipeline)
- AWS Glue (job de ETL)
- Amazon CloudWatch (logs e monitoramento)

---

## Execução do Pipeline (Requisitos 1 a 3)

### 1. Execução do script de extração
O script `extrair_b3.py` deve ser executado localmente. Ele realiza a extração
dos dados do índice Ibovespa, gera o arquivo Parquet diário e envia o arquivo
para o Amazon S3.

Comando:
```bash
python extrair_b3.py
Exemplo de saída esperada:



Dados da B3 extraídos com sucesso!
Arquivo Parquet criado localmente com sucesso!
Arquivo enviado para o S3 com sucesso:
s3://techchallenge-fase2/raw/ibovespa/ingestion_date=2026-01-15/b3.parquet
2. Upload manual via AWS CLI (opcional)
Também é possível realizar o upload manual do arquivo Parquet para o S3 utilizando
a AWS CLI, conforme o exemplo abaixo:


aws s3 cp data/b3_2026-01-15.parquet \
s3://techchallenge-fase2/raw/ibovespa/ingestion_date=2026-01-15/
Saída esperada:


upload: data/b3_2026-01-15.parquet to
s3://techchallenge-fase2/raw/ibovespa/ingestion_date=2026-01-15/b3_2026-01-15.parquet
=======
# fiap-eml-tech-challenge-fase-2
Fase-2 fiapa
>>>>>>> e75ace7265f49b00ba7a719cd5e0dcccd884c2e3
