# Gradius 2 (MSX): notas técnicas

`python3 monta.py ENTRADA.rom SAIDA.rom` reconhece as duas ROMs pelo SHA-1. Textos em `textos.py`, letras em `fonte.py`.

- Mapper Konami SCC, bancos de 8 KB.
- Rotina de texto em 4A6B: [endereço na tela, 2 bytes], letras, FE novo endereço, FF fim. A 4A82 apaga.
- Textos: abertura no banco 10 (A000), meio e fim no banco 14 (8000, com o 10 visível em A000), jogo no banco 3.
- Letras do título e do jogo em ROM 0x177B4. Letras da história em ROM 0x19EF1.
- Os acentos da história ficam no lugar de kanji (ROM 0x12FF8), nos códigos 0x50 e 0x90.
- O acento vai na linha acima da letra e a cedilha na linha abaixo.
- O teste de região (`LD A,(002B)` / `AND 0F`), em 23 lugares, virou `XOR A`. Por isso todo MSX se comporta como japonês: logotipo GRADIUS 2 e roteiro completo.
- Barra de poderes: palavras de 8 blocos por 6 linhas, tabela em ROM 0x1DBD3 (3 bytes antes na edição de Victor Martinez).
- A edição de Victor Martinez esconde a coluna 0 da tela. O `monta.py` recusa texto que comece nela.
- CRC32 igual ao da entrada, por ajuste de 4 bytes livres. As duas ROMs constam em `vampier.db` do MSX_MiSTer.
- Não testado: MiSTer, partida jogada até o fim.
