"""Gera src/data/conversao-unidades.json a partir do relatório de produtos do GestãoClick.

A API do GestãoClick não expõe a "Conversão de unidade" do produto (1 Caixa = 12 Unidade).
A loja exporta o relatório de produtos (colunas Cód. interno, Nome, Grupo, Saída und) e este
script grava o de-para, indexado pelo codigo_interno, que productService.js consulta.

Uso: python scripts/importar-conversao-unidades.py caminho/relatorio_produtos.xlsx
Requer openpyxl (pip install openpyxl).
"""
import json
import sys
from pathlib import Path

import openpyxl

DESTINO = Path(__file__).resolve().parent.parent / 'src' / 'data' / 'conversao-unidades.json'


def main(caminho):
    linhas = list(openpyxl.load_workbook(caminho, read_only=True, data_only=True).worksheets[0].iter_rows(values_only=True))
    cabecalho = next(i for i, linha in enumerate(linhas) if linha and linha[0] and str(linha[0]).startswith('Cód'))
    mapa = {}
    for codigo, nome, _grupo, saida in linhas[cabecalho + 1:]:
        if not codigo:
            continue
        unidades = float(str(saida).replace(',', '.'))
        assert unidades > 0 and unidades.is_integer(), f'Saída und inválida em {codigo} {nome}: {saida}'
        assert str(codigo) not in mapa, f'código repetido: {codigo}'
        mapa[str(codigo).strip()] = {'nome': str(nome).strip(), 'unidades': int(unidades)}
    DESTINO.parent.mkdir(exist_ok=True)
    DESTINO.write_text(json.dumps(dict(sorted(mapa.items())), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f'{len(mapa)} produtos gravados em {DESTINO}')


if __name__ == '__main__':
    main(sys.argv[1])
