#!/usr/bin/env python3
"""monta.py ENTRADA.rom SAIDA.rom - Gradius 2 / Nemesis 2 (MSX, Konami, RC-751) em português: original ou versão de Victor Martinez."""
import sys, zlib, hashlib
from textos import *
from fonte import *

ROMS = {"d63e20369f98487767810a0c57603bef6a2a07e5": 0, "522ae88b30c072fafe40c262da56bd26e8008608": 1}
MARCAS = "0123´`^~¸:?\""                       # desenhadas no lugar de kanji, duas vezes: 0x50 e 0x90
PONTOS = {".": 0x21, ",": 0x22, "'": 0x23, "!": 0x24, "-": 0x25}
# fonte do título e do jogo: ASCII - 0x20. W e Y dão lugar ao MÁX do placar, e o traço (sem uso) ao ´.
def cod_titulo(c):
    if c == "©": return 0x1A
    if c == "´": return 0x20
    if c == " ": return 0
    assert c.isascii() and (c.isdigit() or "A" <= c <= "Z" and c not in "WY"), c
    return ord(c) - 0x20
def rom_titulo(k): return 0x177B4 + (k - (0x10 if k < 0x1D else 0x13)) * 8     # onde está o desenho do código k
def cod_historia(c, segunda=False):
    if c == " ": return 0
    if c in MARCAS: return (0x90 if segunda else 0x50) + MARCAS.index(c)
    k = PONTOS.get(c) or (ord(c) - 0x41 + 7 if c.isalpha() else ord(c) - 0x34 + 1)
    assert 1 <= k <= 0x25 and c not in "WY", c
    return k + (0x60 if segunda else 0)

def tela(itens, cod):
    """Formato do jogo: [endereço] letras, FE [endereço] letras..., FF. Acentos na linha de cima, cedilha na de baixo."""
    partes = []; ocup = {}
    marcas = []
    for l, c, t in itens:
        if c is None: c = (32 - len(t)) // 2
        assert 0 <= l < 24 and 1 <= c and c + len(t) <= 32, t      # a versão de Victor Martinez esconde a coluna 0
        base = ""
        for i, x in enumerate(t):
            b = COMPOSTA.get(x, x); base += b[0]
            if x != " ": assert (l, c + i) not in ocup, t; ocup[l, c + i] = x
            if len(b) > 1: marcas.append((l + (1 if b[1] == "¸" else -1), c + i, b[1]))
        partes.append((l, c, base))
    for l, c, m in marcas:
        assert 0 <= l < 24 and (l, c) not in ocup, (m, l, c, itens); ocup[l, c] = m
        partes.append((l, c, m))
    return b"\xfe".join((0x3800 + l * 32 + c).to_bytes(2, "little") + bytes(cod(x) for x in t) for l, c, t in partes) + b"\xff"

class Espaco:
    """Faixas da ROM liberadas pelos textos antigos."""
    def __init__(s, d, base, cpu, faixas): s.d, s.base, s.cpu, s.f = d, base, cpu, [list(x) for x in faixas]
    def poe(s, b):
        serve = [f for f in s.f if f[1] - f[0] >= len(b)]
        assert serve, ("sem espaço", len(b), s.f)
        f = min(serve, key=lambda f: f[1] - f[0]); o = f[0]; f[0] += len(b)
        s.d[o:o + len(b)] = b
        return (o - s.base + s.cpu).to_bytes(2, "little")
    def sobra(s): return sum(b - a for a, b in s.f)

def troca(d, o, antes, depois):
    antes, depois = bytes.fromhex(antes), bytes(depois)
    assert d[o:o + len(antes)] == antes and len(antes) == len(depois), (hex(o), d[o:o + len(antes)].hex())
    d[o:o + len(depois)] = depois
CODIGO = [(0x21C0, 0x21F0), (0x14000, 0x148B9), (0x15996, 0x15C23)]      # onde há instruções que apontam para os textos
def aponta(d, original, antigo, novo, vezes=1):
    """Troca o operando do LD DE,antigo, ou de todos (procurado na ROM original)."""
    p = b"\x11" + antigo.to_bytes(2, "little"); usos = []
    for a, b in CODIGO:
        i = original.find(p, a, b)
        while i >= 0: usos.append(i); i = original.find(p, i + 1, b)
    assert len(usos) == vezes, (hex(antigo), usos)
    for i in usos: d[i + 1:i + 3] = novo

def crc_igual(d, pos, alvo):
    """Ajusta 4 bytes livres em pos para manter o CRC32 da ROM de entrada, que o MiSTer reconhece."""
    d[pos:pos + 4] = bytes(4); base = zlib.crc32(d); linhas = []
    for i in range(32):
        d[pos + i // 8] = 1 << i % 8; linhas.append((zlib.crc32(d) ^ base, 1 << i)); d[pos + i // 8] = 0
    falta = base ^ alvo; r = 0
    for bit in range(32):
        k = next(k for k, (v, _) in enumerate(linhas) if v >> bit & 1); v, m = linhas.pop(k)
        linhas = [(a ^ v, b ^ m) if a >> bit & 1 else (a, b) for a, b in linhas]
        if falta >> bit & 1: falta ^= v; r ^= m
    d[pos:pos + 4] = r.to_bytes(4, "little"); assert zlib.crc32(d) == alvo

def aplica(d, v):
    original = bytes(d)
    # 1. O jogo só mostra o roteiro completo, com o nome Gradius, em MSX japonês. Vale agora para todos:
    #    LD A,(002B) / AND 0F  vira  XOR A / NOP / NOP / AND 0F
    n = 0; i = d.find(bytes.fromhex("3a2b00e60f"))
    while i >= 0: d[i:i + 3] = b"\xaf\0\0"; n += 1; i = d.find(bytes.fromhex("3a2b00e60f"), i)
    print("testes de região trocados:", n)
    # 2. Fontes
    def poe_letra(o, g): assert len(g) == 8; d[o:o + 8] = g
    for c in "0123456789ABCDEFGHIJKLMNOPQRSTUVXZ´": poe_letra(rom_titulo(cod_titulo(c)), desenho(c))
    for k in range(2): poe_letra(rom_titulo(0x37 + 2 * k), bytes(int(l[k * 8:k * 8 + 8].replace(".", "0").replace("#", "1"), 2) for l in MAX))
    for c, k in PONTOS.items(): poe_letra(0x19EF1 + (k - 0x21) * 8, desenho(c))
    for b in (0x50, 0x90):
        for k, c in enumerate(MARCAS): poe_letra(0x12FF8 + (b + k - 0x26) * 8, desenho(c))
    poe_letra(0x12FF8, desenho("^"))                        # copiado para BF, na tela da cabine
    troca(d, 0x1777B, "10080900", [0x10, 23, 25, 0])        # placar: P, H, I -> P, MÁX
    # 3. Mensagens de dentro das naves inimigas: letras escolhidas da fonte, códigos BB a C6
    let = "ITEMOBDNHU"; troca(d, 0x177A4, "190f150301101412", [ord(c) - 64 for c in let[:8]])
    troca(d, 0x177AC, "05040e0800", [ord(c) - 64 for c in let[8:]] + [1, 1, 0])
    m = lambda t: [0xBB + let.index(c) if c != " " else 0 for c in t]
    troca(d, 0x3725, "bbbcbd00bebfc0c1bdc2c3c4" "c5bcc1c69bc59c", m(OBTIDO) + m(NADA))
    # 4. Barra de poderes: tabela em 9BD3 (9BD0 na outra), 8 colunas de 6 linhas; 1 a 20 em negativo
    t = 0x1DBD3 - 3 * v
    for k, texto in BARRA.items():
        o = 0x14000 + int.from_bytes(d[t + 2 * k:t + 2 * k + 2], "little")
        w = palavra(texto, 62 if k else 44)
        cel = bytes(int(l[i * 8:i * 8 + 8].replace(".", "0").replace("#", "1"), 2) for i in range(8) for l in w)
        if k: d[o:o + 48] = bytes(b ^ 255 for b in cel)
        else:                                               # ATIVAR fica entre os colchetes originais
            novo = bytearray(d[o:o + 48])
            for x in range(12, 52):
                for y in range(6):
                    bit = 128 >> x % 8; p = x // 8 * 6 + y; novo[p] = novo[p] & ~bit | (bit if w[y][x] == "#" else 0)
            d[o:o + 48] = novo
    # 5. Textos
    dif = 12 * v; tit = 1 * v
    A = Espaco(d, 0x14000, 0xA000, [(0x148B9, 0x14B02), (0x14B2E, 0x14CAB), (0x15151, 0x15461), (0x15904, 0x15993 + tit), (0x15C23 + dif, 0x15DFD + dif)])
    Fm = Espaco(d, 0x1C000, 0x8000, [(0x1D22C, 0x1D281), (0x1D28D, 0x1D3B4), (0x1D3C4, 0x1D4C3), (0x1D4C4, 0x1D554)])
    S1 = lambda c: cod_historia(c, True)
    # títulos (dois textos impressos em sequência)
    fixos = {0xB904: tela(TITULO, cod_titulo) + tela(TITULO2, cod_titulo), 0xB936 + tit: tela(APRESENTA, cod_titulo),
             0xB94F + tit: b"\0\x38\xff", 0xB959 + tit: tela(SAGA, cod_titulo)}
    blocos = [("abertura", k, tela(t, S1 if k in SEGUNDA_FONTE else cod_historia)) for k, t in ABERTURA.items()]
    e = d[0x148B9:0x148C2]                                  # emblema de 2 x 2 no alto do prefácio
    assert e == bytes.fromhex("4f383a3cfe6f383b3d"), e.hex()
    blocos = [(a, k, e + b"\xfe" + b if k == 0xA8B9 else b) for a, k, b in blocos]
    blocos += [("titulo", k, b) for k, b in fixos.items()] + [("ultima", 0xBC85 + dif, tela(ULTIMA, cod_historia)), ("abertura", 0x950F, tela(FIM[0x950F], cod_historia))]
    tabelas = {}
    cabine = lambda c: 0xBF if c == "^" else ord(c) - 0x41 + 0xA0
    aponta(d, original, 0x94C4, Fm.poe(tela(EMERGENCIA, cabine)), 2)
    for a, k, b in sorted(blocos, key=lambda x: -len(x[2])):
        novo = A.poe(b)
        aponta(d, original, k, novo)
    for k, t in sorted(FIM.items(), key=lambda x: -len(tela(x[1], cod_historia))):
        if k == 0x950F: continue
        b = tela(t, cod_historia)                           # os bancos 14 e 10 estão visíveis ao mesmo tempo nestas cenas
        novo = (Fm if any(f[1] - f[0] >= len(b) for f in Fm.f) else A).poe(b)
        if k in (0x9317, 0x9361): aponta(d, original, k, novo)
        else:
            n = 0
            for o in list(range(0x1D222, 0x1D22C, 2)) + list(range(0x1D281, 0x1D28D, 2)) + list(range(0x1D3B4, 0x1D3C4, 2)):
                if int.from_bytes(d[o:o + 2], "little") == k and o not in tabelas: tabelas[o] = novo; n += 1
            assert n == 1, (hex(k), n)
    for o, n in tabelas.items(): d[o:o + 2] = n
    # jogo (banco 3)
    q = 0x725A + 6 * v; J = Espaco(d, 0x6000, 0xA000, [(q, q + 163)]); T = JOGO
    cursor = d[0x726F + 6 * v:0x7272 + 6 * v]; assert cursor == b"\x1b\x1c\xff"
    lista = [(0xB25A, "UM", cod_titulo, 0), (0xB264, "DOIS", cod_titulo, 0), (0xB272, "J1", cod_titulo, 0), (0xB27D, "J2", cod_titulo, 0),
             (0xB288, "FIM", cod_titulo, 0xB295), (0xB2A4, "RECORDE", cod_titulo, 0), (0xB2AF, "FINAL", cod_historia, 0xB2BA),
             (0xB2CA, "ESPACO", cod_historia, 0), (0xB2DB, "ATE", cod_historia, 0), (0xB2EE, "VAMOS", cod_historia, 0)]
    corpos = [(k, tela(T[n], c), seg) for k, n, c, seg in lista] + [(0xB26F, cursor, 0)]
    velhos = bytes(d[0x1600:0x2400])
    for k, b, seg in corpos:
        novo = J.poe(b)
        pares = [(k, novo)] + ([(seg, (int.from_bytes(novo, "little") + b.index(0xFE) + 1).to_bytes(2, "little"))] if seg else [])
        for a, n in pares:
            alvo = (a + 6 * v).to_bytes(2, "little"); usos = [i for i in range(len(velhos) - 2) if velhos[i] in (0x11, 0x21) and velhos[i + 1:i + 3] == alvo]
            assert usos, hex(a)
            for i in usos: d[0x1600 + i + 1:0x1600 + i + 3] = n
    # 6. Segunda cópia da fonte: carregada sempre (antes, só fora do Japão)
    troca(d, 0x141CD, "c4aaa2", bytes.fromhex("cdaaa2"))
    troca(d, 0x1421B, "cc42a2", bytes(3)); troca(d, 0x1421F, "c4aaa2", bytes.fromhex("cdaaa2"))
    print("sobra: abertura", A.sobra(), "final", Fm.sobra(), "jogo", J.sobra())
    livre = max(A.f, key=lambda f: f[1] - f[0]); assert livre[1] - livre[0] >= 4
    return livre[1] - 4

if __name__ == "__main__":
    d = bytearray(open(sys.argv[1], "rb").read())
    v = ROMS[hashlib.sha1(d).hexdigest()]                   # erro aqui = ROM diferente das aceitas
    crc = zlib.crc32(d); pos = aplica(d, v); crc_igual(d, pos, crc)
    open(sys.argv[2], "wb").write(d)
