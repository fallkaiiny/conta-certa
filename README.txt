CONTACERTA - CONTROLE FINANCEIRO

COMO EXECUTAR NO COMPUTADOR
1. Instale Python 3.
2. Abra o terminal nesta pasta.
3. Execute: pip install -r requirements.txt
4. Execute: python app.py
5. Abra http://127.0.0.1:5000 no navegador.

PUBLICAÇÃO
O projeto inclui Flask e Gunicorn. Em um serviço compatível com Python:
- Build command: pip install -r requirements.txt
- Start command: gunicorn app:app

IMPORTANTE
Este projeto é uma demonstração e ainda não possui cadastro, login ou separação
de dados por usuário. Não publique informações financeiras reais ou sensíveis.
Antes de publicar para uso real, implemente autenticação, proteção de dados,
uma chave SECRET_KEY segura e armazenamento persistente para o banco SQLite.
