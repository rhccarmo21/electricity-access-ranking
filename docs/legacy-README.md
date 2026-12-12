# Electricity Access Ranking

## Project overview

Comparative electricity access indicators.

## Research or development question

Which territories have the greatest access deficits?

## Objectives and proposed methodology

Compare harmonized access rates and uncertainty; distinguish coverage from reliability.

## Data and evidence

Source versions, access conditions, variable definitions and provenance must be recorded before analytical claims are made.

## Repository structure

The local laboratory baseline reserves `data/`, `src/`, `notebooks/`, `scripts/`, `tests/`, `docs/` and `reports/`. Existing project-specific directories may coexist. Empty directories may not appear in Git.

## Reproducibility and limitations

Execution instructions, dependencies, data availability and validation results require confirmation against the selected code revision. No new results or verified execution are claimed by this documentation update.

## Project status

Documented project scope — implementation and reproducibility not independently verified in this editorial pass.

## Licensing

Consult the applicable repository license and third-party data terms; this README grants no additional rights.

---

## Historical project documentation

The following material reproduces the previously published README in its original language. It records historical project descriptions, methods, reported results and execution instructions, not a new validation. Where it conflicts with the current overview, the discrepancy remains open for project-level review. Historical claims, links, commands and dependencies have not been independently verified.


# ⚡ Electricity Access Ranking

[![Licença MIT](https://img.shields.io/badge/Licença-MIT-green)](https://pt.wikipedia.org/wiki/Licen%C3%A7a_MIT)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/downloads/)
[![GeoPandas](https://img.shields.io/badge/GeoPandas-Geospatial_analysis-blue)](https://geopandas.org/)

## 📌 Sumário
1. [Visão Geral](#-visão-geral)  
2. [Indicadores-Chave](#-indicadores-chave)
3. [Fontes de Dados](#-fontes-de-dados)
4. [Metodologia](#-metodologia)
5. [Instalação](#-instalação)
6. [Como Usar](#-como-usar)
7. [Exemplos](#-exemplos)
8. [Rankings Pré-construídos](#-rankings-pré-construídos)
9. [Contribuição](#-contribuição)
10. [Contato](#-contato)

---

## 🌐 Visão Geral

Sistema de monitoramento de eletrificação que permite:

- 🏘️ **Ranking de acesso por região** (país, estado, município)
- 📉 **Identificação de "desertos energéticos"**
- 🔄 **Análise temporal** (2000-2023)
- ⚡ **Correlação com desenvolvimento socioeconômico**

**Aplicações:**
- Priorização de investimentos em infraestrutura
- Avaliação de programas de eletrificação rural
- Estudos de impacto econômico
- Formulação de políticas públicas

---

## 📊 Indicadores-Chave

### Métricas Principais
| Indicador | Fórmula | Fonte | Periodicidade |
|-----------|---------|-------|---------------|
| Taxa de Eletrificação | `Domicílios com acesso/Total` | Censo | Decenal |
| Déficit Absoluto | `Pop. sem acesso` | PNAD | Anual |
| Índice de Progresso | `(Atual - Anterior)/Anterior` | SNIS | Anual |
| Disparidade Regional | `Max(Taxa) - Min(Taxa)` | MME | Trimestral |

```python
from energy_access import calculate_deficit

deficit = calculate_deficit(
    region='norte', 
    level='municipal',
    year=2022
)
```

---

## 📂 Fontes de Dados

| Fonte | Variáveis | Cobertura | Atualização |
|-------|-----------|-----------|-------------|
| Censo IBGE | Domicílios com energia | Municipal | 2022 |
| PNAD Contínua | Acesso per capita | Estadual | Trimestral |
| SNIS | Qualidade do serviço | Municipal | Anual |
| ANEEL | Localidades não atendidas | Localidade | Diário |

**Estrutura Básica:**
```python
import pandas as pd

df = pd.read_csv('aneel_nao_atendidas.csv')
print(df.groupby('UF')['DOMICILIOS'].sum())
```

---

## 🔍 Metodologia

1. **Padronização de Dados**:
   - Unificação de classificações territoriais (IBGE vs ANEEL)
   - Tratamento de valores missing (imputação espacial)

2. **Análise Espacial**:
   ```python
   from energy_access import plot_access_map

   plot_access_map(
       year=2022,
       level='state',
       title='Acesso à Energia por Estado (2022)'
   )
   ```

3. **Modelos de Priorização**:
   - Índice composto (acesso + renda + IDH)
   - Análise de clusters espaciais

---

## ⚙️ Instalação

### Via pip
```bash
pip install electricity-access
```

### Com dependências geoespaciais
```bash
pip install electricity-access[geo]
```

### Docker
```bash
docker pull energyaccess/ranking:latest
```

---

## 🚀 Como Usar

### 1. Gerar Ranking Personalizado
```python
from energy_access import generate_ranking

ranking = generate_ranking(
    regions=['norte', 'nordeste'],
    criteria=['access_rate', 'progress_index'],
    weights=[0.7, 0.3]
)
```

### 2. Painel Interativo
```bash
streamlit run app/dashboard.py --server.port 8501
```

### 3. API REST
```bash
curl -X GET "http://api.energyaccess.org/v1/ranking?level=municipal&year=2022"
```

---

## 📈 Exemplos Práticos

### Caso 1: Análise de Disparidades
```python
from energy_access import calculate_regional_gap

gap = calculate_regional_gap(
    reference='sul',
    compare='norte',
    year=2022
)
print(f"Diferença: {gap:.2f} pontos percentuais")
```

### Caso 2: Priorização de Investimentos
```python
priority_list = get_priority_municipalities(
    min_population=1000,
    max_access=0.65,
    states=['PA', 'AM', 'AC']
)
```

---

## 🏆 Rankings Pré-construídos

### Top 10 Municípios (2022)
| Posição | Município | UF | Taxa (%) |
|---------|-----------|----|----------|
| 1 | São Caetano do Sul | SP | 99.98 |
| 2 | Águas de São Pedro | SP | 99.97 |
| ... | ... | ... | ... |
| 5570 | Atalaia do Norte | AM | 48.21 |

**Download:**
[📥 Ranking Completo (CSV)](data/rankings/full_2022.csv)

---

## 🗂 Estrutura do Projeto

```
electricity-access/
├── data/
│   ├── raw/              # Microdados do Censo/ANEEL
│   ├── processed/        # Dados harmonizados
├── notebooks/
│   ├── gap_analysis.ipynb # Análise de disparidades
├── energy_access/
│   ├── core/             # Cálculos de acesso
│   ├── geo/              # Ferramentas espaciais
│   ├── api/              # Endpoints REST
├── docs/
│   ├── methodology.pdf   # Documentação técnica
└── docker-compose.yml
```

---

## 🤝 Contribuição

1. **Adicionar Fontes de Dados**:
   ```python
   class NewDataSource(EnergyData):
       def __init__(self):
           self.name = "ONS Microdados"
           self.coverage = "Regional"
   ```

2. **Padrões de Código**:
   ```python
   def calculate_access_rate(connected: int, total: int) -> float:
       """Calcula taxa de acesso com tratamento de divisão por zero"""
       return connected/total if total > 0 else 0.0
   ```

3. **Testes**:
   ```bash
   pytest tests/test_priority_calculation.py -v
   ```

---

## 📧 Contato

**Equipe de Infraestrutura Energética**  
[pesquisa.energia@mme.gov.br](mailto:pesquisa.energia@mme.gov.br)

**Parcerias Institucionais**  
[parcerias@aneel.gov.br](mailto:parcerias@aneel.gov.br)

**Acesso ao Ranking Interativo**  
[![Portal](https://img.shields.io/badge/Portal_MME-Acesse_Aqui-blue)](https://energia.gov.br/ranking)

---

💡 **Para Gestores Públicos:**  
Baixe nosso kit para planejamento:  
[📘 Guia de Expansão de Acesso](docs/expansion_guide.pdf)

> **Nota Técnica:** Domicílios considerados sem acesso quando utilizam fontes alternativas (lamparina, gerador etc.) como principal fonte de energia.
```

### Destaques Específicos:

1. **Integração Multifonte**: Combina dados do Censo, ANEEL e SNIS
2. **Foco em Disparidades**: Métricas específicas para análise de desigualdades
3. **Pronto para Ação**: Listas de priorização para investimentos
4. **Atualização Contínua**: Compatível com fontes de dados trimestrais
5. **Visão Multinível**: Rankings nacional, estadual e municipal

### Para Implementação:

1. Baixar microdados do Censo (variável V0212)
2. Cruzar com geolocalização de redes da ANEEL
3. Adicionar camadas de infraestrutura existente
4. Implementar alertas para áreas críticas
