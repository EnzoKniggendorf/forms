[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![Selenium Version](https://img.shields.io/badge/selenium-4.x-green)](https://www.selenium.dev/)
[![Licença MIT](https://img.shields.io/badge/licença-MIT-yellow)](LICENSE)

# 🤖 Projeto RPA com Selenium

Bot em Python que preenche automaticamente o **Automation Practice Form** ([demoqa.com](https://demoqa.com/automation-practice-form)) usando dados simulados do Mockaroo e upload de imagem.

---

## 📚 Índice

* [Estrutura do Projeto](#-estrutura-do-projeto)
* [Começando](#-começando)
* [Pré-requisitos](#pré-requisitos)
* [Instalação](#instalação)
* [Uso](#-uso)
* [Funcionalidades](#-funcionalidades)
* [Contribuindo](#-contribuindo)
* [Licença](#-licença)

---

## 🗂 Estrutura do Projeto

```text
projeto/
├── venv/                 # Ambiente virtual Python (criado localmente, não versionado)
├── data/
│   └── data.csv          # Dataset gerado pelo Mockaroo
├── imagens/
│   └── foto.jpg          # Imagem para upload (JPG/PNG)
├── requirements.txt      # Dependências do projeto
└── fill_form.py          # Script principal de automação
```

---

## 🚀 Começando

### Pré-requisitos

* Python 3.8+
* Git (opcional)

### Instalação

Clone o repositório:

```bash
git clone https://github.com/SEU_USUARIO/projeto.git
cd projeto
```

Crie e ative o ambiente virtual:

```bash
# Linux/macOS
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

Instale as dependências:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## ⚙️ Uso

### Prepare os dados:

* Coloque seu arquivo CSV em `data/data.csv`
* Insira a imagem em `imagens/foto.jpg`

### Execute o script:

```bash
python fill_form.py
```

### Acompanhe a execução:

* O navegador será aberto automaticamente
* Cada registro do CSV será processado sequencialmente
* O formulário será submetido após cada preenchimento

---

## ✨ Funcionalidades

### ✅ Preenchimento completo de campos:

* Nome, e-mail, telefone
* Gênero, data de nascimento
* Endereço, hobbies, matérias

### 🖼 Upload automático de imagem:

* Suporte para JPG e PNG
* Caminho configurável

### 🎯 Interação com elementos complexos:

* Dropdowns dinâmicos (Subjects)
* Seleção de estado e cidade
* Date Picker personalizado

### ⚡ Configuração simplificada:

* Gerenciamento automático de drivers (Selenium 4)
* Timeouts configuráveis

---

## 🤝 Contribuindo

1. Faça um fork do projeto
2. Crie sua branch:

```bash
git checkout -b feat/nova-feature
```

3. Commit suas mudanças:

```bash
git commit -m "feat: Minha nova feature"
```

4. Push para a branch:

```bash
git push origin feat/nova-feature
```

5. Abra um Pull Request

---

## 📝 Licença

Este projeto está licenciado sob a MIT License - veja o arquivo [LICENSE](LICENSE) para detalhes.
