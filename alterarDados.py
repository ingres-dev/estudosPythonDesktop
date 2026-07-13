import json
from pathlib import Path

# Arquivo JSON onde os dados serão salvos (mesmo diretório)
DATA_FILE = Path(__file__).with_name('dadosPix.json')


def carregar():
    """Carrega dados do arquivo JSON. Retorna dict com 'nome' e 'chave'."""
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding='utf-8'))
        except Exception:
            # Se o JSON estiver inválido, retorna valores vazios
            return {'nome': '', 'chave': ''}
    return {'nome': '', 'chave': ''}


def salvar(dados: dict):
    """Salva o dicionário `dados` no arquivo JSON."""
    DATA_FILE.write_text(json.dumps(dados, ensure_ascii=False, indent=4), encoding='utf-8')


def atualizar(nome: str | None = None, chave: str | None = None) -> dict:
    """Atualiza os campos passados e salva no JSON. Retorna o conteúdo final."""
    dados = carregar()
    if nome is not None:
        dados['nome'] = nome
    if chave is not None:
        dados['chave'] = chave
    salvar(dados)
    return dados


def main():
    print('Deixe em branco para manter o valor atual.')
    nome = input('Digite o novo nome: ').strip()
    chave = input('Digite a nova chave: ').strip()
    nome = None if nome == '' else nome
    chave = None if chave == '' else chave
    novos = atualizar(nome, chave)
    print('Dados atualizados:', novos)


if __name__ == '__main__':
    main()