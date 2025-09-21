# Basics MVC
## Description
El objetivo de este proyecto es hacer una practica sencilla de las herramientas de python para crear una api rest con fastapi y tortoise-orm.
## Installation
### Install scoop
```bash
 (Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

### Install pipx
```bash
 scoop install pipx
```

### Install poetry 
```bash
 pipx install poetry
```

### Install fastapi 
```bash
 poetry add "fastapi[standard]"
```

### Install tortoise-orm 
```bash
 pip install tortoise-orm[asyncmy]
```

## Config venv
```bash
 python -m venv venv13
```

```bash
 ./venv13/Scripts/activate
```

### Run the fastapi app
```bash
 poetry run fastapi dev .\main.py
```

### Run the tortoise-orm
```bash
 poetry run tortoise-orm init
```

### Run the aiomysql    
```bash
poetry add aiomysql
```
