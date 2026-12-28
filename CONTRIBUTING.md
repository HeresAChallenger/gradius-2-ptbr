# Como contribuir

## Relatar um erro

Use um dos [formulários](../../issues/new/choose). Um erro por relato facilita a correção.

**Não envie ROMs nem links para ROMs**, em relatos ou em pull requests. Capturas de tela podem.

## Corrigir um texto

Os textos em português ficam em `ferramentas/textos.py`, com linha e coluna de cada um. Só maiúsculas. As palavras da barra de poderes ficam em `BARRA`, no mesmo arquivo. O desenho das letras fica em `fonte.py`.

As letras W e Y não podem ser usadas nos textos da história, do título e dos avisos.

## Gerar a ROM e o patch

Com Python 3 e a sua ROM sem tradução (o programa reconhece qual das duas é):

```sh
cd ferramentas
python3 monta.py entrada.rom saida.rom
python3 bps.py entrada.rom saida.rom novo.bps
```

O `monta.py` para com um erro se um texto não couber no espaço. Os detalhes estão em [docs/notas-tecnicas.md](docs/notas-tecnicas.md).
