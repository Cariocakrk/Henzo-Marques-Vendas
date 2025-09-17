# Sistema de Vendas - Loja Escolar

## Descrição
Sistema web de vendas para uma loja escolar, desenvolvido com FastAPI no backend e HTML/CSS/JavaScript puro no frontend.

## Tecnologias Utilizadas
- Frontend:
  - HTML5
  - CSS3 (Flexbox/Grid)
  - JavaScript (ES6+)
  - Fonte: Poppins/Inter
- Backend:
  - Python
  - FastAPI
  - SQLAlchemy
  - SQLite
- Ferramentas:
  - VS Code
  - Git/GitHub
  - Thunder Client/Insomnia

## Como Executar

### Backend
1. Entre na pasta backend:
```bash
cd backend
```

2. Crie um ambiente virtual Python:
```bash
python -m venv venv
```

3. Ative o ambiente virtual:
```bash
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

5. Execute o servidor:
```bash
uvicorn app:app --reload
```

### Frontend
1. Abra a pasta frontend em um navegador ou use um servidor local
2. O sistema estará disponível em `http://localhost:8000`

## Funcionalidades
- Catálogo de produtos com grid responsivo
- Carrinho de compras persistente (localStorage)
- Aplicação de cupom de desconto (ALUNO10)
- Gestão de estoque
- Interface administrativa para produtos

## Autor
Henzo Marques
