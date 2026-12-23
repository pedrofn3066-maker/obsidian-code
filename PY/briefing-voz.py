#!/usr/bin/env python3
"""Converte o roteiro do briefing diário em áudio .m4a.

Uso: python3 PY/briefing-voz.py "<roteiro.txt>" "<saida.m4a>" [--reserva]

Voz principal: Siri "Voz 2" (com.apple.siri.natural.Sandra). Ela só aparece para
script interpretado pelo `swift`, não para binário compilado; por isso o Swift
vai embutido aqui. Se falhar, demorar ou sair cortada, usa a Luciana (`say`).
--reserva força a Luciana (para teste).
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

VOZ = "com.apple.siri.natural.Sandra"
LIMITE_S = 90          # tempo máximo da voz principal
MIN_S_POR_PALAVRA = 0.25  # abaixo disso o áudio saiu cortado

SWIFT = r'''
import AVFoundation
let a = CommandLine.arguments
let texto = try! String(contentsOfFile: a[2], encoding: .utf8)
guard let v = AVSpeechSynthesisVoice.speechVoices().first(where: { $0.identifier == a[1] }) else {
  print("voz não encontrada"); exit(1)
}
let s = AVSpeechSynthesizer(); let u = AVSpeechUtterance(string: texto); u.voice = v
var f: AVAudioFile?; var frames = 0; var ultimo = Date(); let inicio = Date()
s.write(u) { b in
  guard let p = b as? AVAudioPCMBuffer, p.frameLength > 0 else { return }
  do {
    if f == nil {
      f = try AVAudioFile(forWriting: URL(fileURLWithPath: a[3]), settings: p.format.settings,
                          commonFormat: p.format.commonFormat, interleaved: p.format.isInterleaved)
    }
    try f!.write(from: p)
  } catch { print("erro ao gravar: \(error)"); exit(2) }
  frames += Int(p.frameLength); ultimo = Date()
}
// O sintetizador nem sempre avisa que terminou: 4 s sem áudio novo é o fim.
while true {
  RunLoop.main.run(until: Date(timeIntervalSinceNow: 0.2))
  if frames > 0 && Date().timeIntervalSince(ultimo) > 4 { f = nil; exit(0) }
  if frames == 0 && Date().timeIntervalSince(inicio) > 25 { print("sem áudio"); exit(3) }
}
'''


def duracao(arq):
    r = subprocess.run(["afinfo", str(arq)], capture_output=True, text=True)
    m = re.search(r"estimated duration: ([\d.]+)", r.stdout)
    return float(m.group(1)) if m else 0.0


def converter(origem, destino):
    subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", str(origem), str(destino)], check=True)


def voz_principal(texto, tmp, destino):
    limpo = re.sub(r"\s*\[\[slnc \d+\]\]\s*", "\n\n", texto).strip()
    (tmp / "t.txt").write_text(limpo, encoding="utf-8")
    (tmp / "tts.swift").write_text(SWIFT, encoding="utf-8")
    r = subprocess.run(["swift", str(tmp / "tts.swift"), VOZ, str(tmp / "t.txt"), str(tmp / "v.caf")],
                       capture_output=True, text=True, timeout=LIMITE_S)
    if r.returncode:
        raise RuntimeError((r.stdout + r.stderr).strip()[-300:] or f"código {r.returncode}")
    seg, minimo = duracao(tmp / "v.caf"), len(limpo.split()) * MIN_S_POR_PALAVRA
    if seg < minimo:
        raise RuntimeError(f"áudio cortado: {seg:.0f}s, mínimo {minimo:.0f}s")
    converter(tmp / "v.caf", destino)


def voz_reserva(roteiro, tmp, destino):
    subprocess.run(["say", "-v", "Luciana", "-r", "185", "-f", str(roteiro), "-o", str(tmp / "l.aiff")], check=True)
    converter(tmp / "l.aiff", destino)


def main():
    args = [x for x in sys.argv[1:] if x != "--reserva"]
    if len(args) != 2:
        sys.exit(__doc__)
    roteiro, destino = Path(args[0]), Path(args[1])
    texto = roteiro.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory() as d:
        tmp, usada = Path(d), "Voz 2"
        try:
            if "--reserva" in sys.argv:
                raise RuntimeError("pedida por --reserva")
            voz_principal(texto, tmp, destino)
        except Exception as e:  # qualquer falha cai na reserva
            usada = f"Luciana (reserva: {e})"
            voz_reserva(roteiro, tmp, destino)
    print(f"voz: {usada} · duração: {duracao(destino):.0f}s · {destino}")


if __name__ == "__main__":
    main()
